"""Loopback-only preview with verified, non-overwriting export receipts.

No upload to external services. Revisions are new, independently checked deliveries. Every save is an explicit
page action, authenticated by a per-process token and exact same-origin check.
"""
import argparse
import errno
import json
import re
import secrets
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

import kaos_model as k
import review_workflow as workflow


def frozen_text(model, root, filename, embedded_key=None):
    """Read the exact rendering issued with this version, including HTML-only diagrams."""
    root = Path(root)
    k.require((root/'manifest.json').is_file(), 'Missing delivery manifest')
    manifest = k.load(root/'manifest.json')
    k.require(manifest.get('model') == k.binding(model), 'Different delivery model')
    hashes = {item['path']: item['sha256'] for item in manifest['files']}
    path = 'goal-model.html' if embedded_key and filename not in hashes else filename
    k.require(path in hashes, 'Missing delivery file')
    raw = (root/path).read_bytes()
    k.require(k.digest(raw) == hashes[path], 'Delivery file changed')
    if path == filename:
        return raw.decode('utf-8')
    match = re.search(rb'<script id="payload" type="application/json">(.*?)</script>', raw, re.S)
    k.require(match, 'Missing embedded diagrams')
    payload = json.loads(match.group(1))
    k.require(payload['model'] == model, 'Different embedded model')
    return payload[embedded_key]


def save_export(model, root, body):
    require = k.require
    require(isinstance(body, dict), 'Invalid save request')
    kind, content = body.get('kind'), body.get('content')
    require(isinstance(content, str) and len(content.encode('utf-8')) <= 8*1024*1024, 'Invalid export size')
    if kind in {'feedback', 'draft'}:
        packet=json.loads(content)
        k.validate_feedback(packet,model,kind=='feedback')
        require(packet['status'] == ('submitted' if kind=='feedback' else 'draft'), 'Feedback export status mismatch')
        stem,ext='review-feedback' if kind=='feedback' else 'review-feedback-draft','json'
    elif kind=='feedback-md':
        # Human-readable derived text can be saved, but is not importable proof.
        require(content.startswith('# 审核意见\n'), 'Invalid opinion summary')
        stem,ext='review-feedback','md'
    elif kind=='model-json':
        require(k.object_hash(json.loads(content)) == k.object_hash(model), 'Different model export')
        stem,ext='goal-model','json'
    elif kind=='model-md':
        require(content == frozen_text(model,root,'goal-model.md'), 'Different model text')
        stem,ext='goal-model','md'
    elif kind=='model-svg':
        require(content == frozen_text(model,root,'goal-model.svg','svg'), 'Different model diagram')
        stem,ext='goal-model','svg'
    elif kind=='relations-svg':
        require(model['schema_version'] == k.SCHEMA2 and
                content == frozen_text(model,root,'goal-relations.svg','relations_svg'), 'Different relation diagram')
        stem,ext='goal-relations','svg'
    else:
        raise ValueError('Unsupported export kind')
    directory=(Path(root)/'exports').resolve()
    require(directory.parent == Path(root).resolve(), 'Unsafe export directory')
    directory.mkdir(exist_ok=True)
    name=stem+'-'+secrets.token_hex(6)+'.'+ext
    target=directory/name
    raw=content.encode('utf-8')
    with target.open('xb') as handle:
        handle.write(raw)
    require(k.digest(target.read_bytes()) == k.digest(raw), 'Written export verification failed')
    return dict(path=str(target),relative_path='exports/'+name,sha256=k.digest(raw),bytes=len(raw))


def make_server(root, port=0):
    root = Path(root).resolve()
    initial = workflow.verified(root)
    token = secrets.token_urlsafe(32)

    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(root), **kwargs)

        def log_message(self, *args):
            pass

        def origin(self):
            return 'http://127.0.0.1:' + str(self.server.server_port)

        def valid_host(self):
            return self.headers.get('Host') == self.origin()[7:]

        def reply(self, status, value, mime='application/json'):
            raw = value if isinstance(value, bytes) else k.encode(value)
            self.send_response(status)
            self.send_header('Content-Type', mime + '; charset=utf-8')
            self.send_header('Content-Length', str(len(raw)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.end_headers()
            if self.command != 'HEAD':
                self.wfile.write(raw)

        def route(self):
            path = unquote(urlsplit(self.path).path)
            if not path.startswith('/view/'):
                return root, initial, '/', path.lstrip('/')
            _, _, version, name = path.split('/', 3)
            for folder, model in workflow.lineage(root).items():
                if model['version'] == version:
                    return folder, model, '/view/' + version + '/', name
            raise ValueError('找不到这个版本')

        def do_HEAD(self):
            self.do_GET()

        def do_GET(self):
            if not self.valid_host():
                self.send_error(403)
                return
            try:
                folder, model, prefix, name = self.route()
                if name in {'', 'goal-model.html'}:
                    page = frozen_text(model, folder, 'goal-model.html')
                    versions = workflow.lineage(root)
                    latest = versions[next(reversed(versions))]['version']
                    config = json.dumps(dict(endpoint=prefix+'__goalforge_save', review=prefix+'__goalforge_review',
                                             latest=latest, storage=k.digest(str(folder).encode('utf-8')),
                                             token=token), ensure_ascii=True).replace('<', '\\u003c')
                    page = page.replace('<script id="payload"', '<script id="local-save-config" type="application/json">'
                                        + config + '</script><script id="payload"', 1)
                    self.reply(200, page.encode('utf-8'), 'text/html')
                    return
                # Do not expose other project files, workspaces or partially staged versions.
                if re.fullmatch(r'reviews/[a-f0-9]{20}/(?:review-feedback\.json|revision-request\.json|review-summary\.md)', name):
                    workflow.read_review(folder, model, name.split('/')[1])
                else:
                    paths = {item['path'] for item in k.load(folder/'manifest.json')['files']}
                    k.require(name in paths or name == 'manifest.json', 'Unknown file')
                target = (folder/name).resolve()
                k.require(folder in target.parents and target.is_file(), 'Unknown file')
                mime = {'.md': 'text/plain', '.txt': 'text/plain', '.json': 'application/json',
                        '.svg': 'image/svg+xml'}.get(target.suffix, 'application/octet-stream')
                self.reply(200, target.read_bytes(), mime)
            except (ValueError, KeyError, TypeError, OSError, AttributeError):
                self.send_error(404)

        def do_POST(self):
            if (not self.valid_host() or self.headers.get('Origin') != self.origin()
                    or not secrets.compare_digest(self.headers.get('X-GoalForge-Token', ''), token)):
                self.reply(403, dict(error='请在原本地审核页面操作'))
                return
            try:
                folder, model, prefix, name = self.route()
                k.require(name in {'__goalforge_save', '__goalforge_review'} and self.path == prefix + name, '未知操作')
                k.require(self.headers.get_content_type() == 'application/json', 'JSON required')
                size = int(self.headers.get('Content-Length', '0'))
                k.require(0 < size <= 10*1024*1024, 'Invalid request size')
                body = json.loads(self.rfile.read(size).decode('utf-8'))
                k.require(isinstance(body, dict), '无效的请求')
                k.require(k.binding(k.load(folder/'goal-model.json')) == k.binding(model), '模型已变化，请重新打开')
                if name == '__goalforge_review':
                    k.require(body.get('model') == k.binding(model), '审核页面版本不一致')
                    result = workflow.run(folder, body.get('action'), body, body['model'])
                else:
                    result = save_export(model, folder, body)
                self.reply(200, result)
            except (ValueError, KeyError, TypeError, OSError, AttributeError, IndexError) as error:
                self.reply(400, dict(error=str(error)))

    return ThreadingHTTPServer(('127.0.0.1', port), Handler)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('delivery', type=Path)
    parser.add_argument('--port', type=int)
    parser.add_argument('--open', action='store_true', help='Open the local review in the default browser')
    parser.add_argument('--latest', action='store_true', help='Open the newest checked revision')
    args = parser.parse_args()
    if args.latest:
        args.delivery = next(reversed(workflow.lineage(args.delivery.resolve())))
    try:
        server = make_server(args.delivery, args.port if args.port is not None else 8772)
    except OSError as exc:
        if args.port is not None or exc.errno != errno.EADDRINUSE:
            raise
        server = make_server(args.delivery, 0)
    url = 'http://127.0.0.1:' + str(server.server_port) + '/goal-model.html'
    print('Local review: ' + url, flush=True)
    print('Review archive: ' + str(args.delivery.resolve()/'reviews'), flush=True)
    print('Keep this window open while reviewing. Press Ctrl+C to stop.', flush=True)
    try:
        if args.open:
            webbrowser.open(url)
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == '__main__':
    main()
