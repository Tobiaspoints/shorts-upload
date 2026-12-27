cd /root/btw && npx esbuild src/render.tsx --bundle --platform=node --external:@resvg/resvg-js --define:process.env.NODE_ENV='"production"' --outfile=render.js --log-level=warning
