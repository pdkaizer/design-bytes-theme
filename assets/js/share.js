// Share links (partials/share.hbs): shows "Copy link" and "Share…" only
// where the browser supports them, and wires them up. The network links
// are plain links and need no script.
export default function share() {
    const section = document.querySelector('.gh-share');
    if (!section) return;

    const status = section.querySelector('[data-share-status]');
    const copyButton = section.querySelector('[data-share-copy]');
    const nativeButton = section.querySelector('[data-share-native]');
    let clearStatus;

    const announce = (message) => {
        status.textContent = message;
        clearTimeout(clearStatus);
        clearStatus = setTimeout(() => { status.textContent = ''; }, 3000);
    };

    if (copyButton && navigator.clipboard) {
        copyButton.closest('li').hidden = false;
        copyButton.addEventListener('click', async () => {
            try {
                await navigator.clipboard.writeText(copyButton.dataset.shareCopy);
                announce('Link copied');
            } catch {
                announce("Couldn't copy the link");
            }
        });
    }

    if (nativeButton && navigator.share) {
        nativeButton.closest('li').hidden = false;
        nativeButton.addEventListener('click', async () => {
            try {
                await navigator.share({
                    title: nativeButton.dataset.shareTitle,
                    url: nativeButton.dataset.shareUrl,
                });
            } catch {
                // Closing the share sheet rejects too; nothing to report.
            }
        });
    }
}
