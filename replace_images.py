import re

def process_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Find and replace picsum photos links and hero-slide.jpg
    content = re.sub(
        r'https://picsum\.photos/seed/[a-zA-Z0-9]+/(\d+)/(\d+)',
        r'YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE',
        content
    )
    content = content.replace('hero-slide.jpg', 'YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE')

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

process_file("index.html")
process_file("admin.html")
process_file("admin/index.html")
