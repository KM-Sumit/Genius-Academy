import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace placeholders with AI images
content = content.replace('YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE', 'images/school_hero.png', 1)
content = content.replace('YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE', 'images/science_lab.png', 1)
content = content.replace('YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE', 'images/smart_class.png', 1)
content = content.replace('YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE', 'images/computer_lab.png', 1)
content = content.replace('YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE', 'images/gallery_library.png', 2) # It has 2 per block due to lightbox
content = content.replace('YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE', 'images/gallery_sports.png', 2)
content = content.replace('YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE', 'images/gallery_classroom.png', 2)
content = content.replace('YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE', 'images/gallery_hostel.png', 2)
# Any remaining ones can default to something else if needed, but that should be all of them.

# Add video slide
video_slide = """
            <div class="slide">
                <video autoplay loop muted playsinline class="w-full h-full object-cover">
                    <source src="https://www.w3schools.com/html/mov_bbb.mp4" type="video/mp4">
                </video>
                <div class="absolute inset-0 bg-gradient-to-t from-slate-900 via-slate-900/50 to-transparent flex flex-col justify-end items-center pb-40 text-center px-4 pointer-events-none">
                    <h2 class="text-4xl md:text-6xl font-bold text-white mb-4 drop-shadow-lg">Experience the Campus</h2>
                </div>
            </div>
"""

# Find the end of the slider div
slider_end = content.find('<button id="prevSlide"')
if slider_end != -1:
    content = content[:slider_end] + video_slide + content[slider_end:]

# Update the dots to include a 4th dot for the video
dots_end = content.find('</div>', content.find('id="sliderDots"'))
if dots_end != -1:
    new_dot = '\n                <button class="dot w-3 h-3 rounded-full bg-white/60 hover:bg-white transition-all" data-index="3"></button>'
    content = content[:dots_end] + new_dot + content[dots_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)
