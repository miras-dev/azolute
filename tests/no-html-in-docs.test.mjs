// The deploy uploads every .html file in the repo to azolute.one (deploy.yml,
// "Deploy HTML files"), whatever folder it is in. Working files must not be .html.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';

const ROOT = fileURLToPath(new URL('..', import.meta.url));

function htmlUnder(dir) {
    const found = [];
    for (const e of readdirSync(join(ROOT, dir), { withFileTypes: true })) {
        const rel = join(dir, e.name);
        if (e.isDirectory()) found.push(...htmlUnder(rel));
        else if (e.name.endsWith('.html')) found.push(rel);
    }
    return found;
}

test('no .html files under docs/, tests/ or scripts/ (they would go live)', () => {
    for (const dir of ['docs', 'tests', 'scripts']) assert.deepEqual(htmlUnder(dir), [], dir);
});
