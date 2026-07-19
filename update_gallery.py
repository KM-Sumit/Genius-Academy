import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace the gallery Grid section with static items
static_gallery_html = """            <div class="grid grid-cols-2 md:grid-cols-4 gap-4" id="galleryGrid">
                <!-- 4 Photos Only - Add your Google Drive Links Below -->
                
                <div class="relative group aspect-square rounded-xl overflow-hidden cursor-pointer shadow-sm border border-slate-100" onclick="openLightbox('YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE')">
                    <img src="YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE" class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110">
                    <div class="absolute inset-0 bg-white/20 backdrop-blur-[2px] transition-colors duration-300 flex items-center justify-center opacity-0 group-hover:opacity-100">
                        <div class="w-12 h-12 bg-white rounded-full flex items-center justify-center shadow-lg transform scale-50 group-hover:scale-100 transition-transform duration-300"><span class="iconify text-brandOrange" data-icon="heroicons:magnifying-glass-plus" data-width="24"></span></div>
                    </div>
                </div>

                <div class="relative group aspect-square rounded-xl overflow-hidden cursor-pointer shadow-sm border border-slate-100" onclick="openLightbox('YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE')">
                    <img src="YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE" class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110">
                    <div class="absolute inset-0 bg-white/20 backdrop-blur-[2px] transition-colors duration-300 flex items-center justify-center opacity-0 group-hover:opacity-100">
                        <div class="w-12 h-12 bg-white rounded-full flex items-center justify-center shadow-lg transform scale-50 group-hover:scale-100 transition-transform duration-300"><span class="iconify text-brandOrange" data-icon="heroicons:magnifying-glass-plus" data-width="24"></span></div>
                    </div>
                </div>

                <div class="relative group aspect-square rounded-xl overflow-hidden cursor-pointer shadow-sm border border-slate-100" onclick="openLightbox('YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE')">
                    <img src="YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE" class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110">
                    <div class="absolute inset-0 bg-white/20 backdrop-blur-[2px] transition-colors duration-300 flex items-center justify-center opacity-0 group-hover:opacity-100">
                        <div class="w-12 h-12 bg-white rounded-full flex items-center justify-center shadow-lg transform scale-50 group-hover:scale-100 transition-transform duration-300"><span class="iconify text-brandOrange" data-icon="heroicons:magnifying-glass-plus" data-width="24"></span></div>
                    </div>
                </div>

                <div class="relative group aspect-square rounded-xl overflow-hidden cursor-pointer shadow-sm border border-slate-100" onclick="openLightbox('YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE')">
                    <img src="YOUR_GOOGLE_DRIVE_IMAGE_LINK_HERE" class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110">
                    <div class="absolute inset-0 bg-white/20 backdrop-blur-[2px] transition-colors duration-300 flex items-center justify-center opacity-0 group-hover:opacity-100">
                        <div class="w-12 h-12 bg-white rounded-full flex items-center justify-center shadow-lg transform scale-50 group-hover:scale-100 transition-transform duration-300"><span class="iconify text-brandOrange" data-icon="heroicons:magnifying-glass-plus" data-width="24"></span></div>
                    </div>
                </div>

            </div>"""

content = re.sub(
    r'<div class="grid grid-cols-2 md:grid-cols-4 gap-4" id="galleryGrid">[\s\S]*?</div>',
    static_gallery_html,
    content
)

# Remove the JS gallery generation block
js_to_remove_pattern = r'// Gallery Generation \(4 photos\).*?galleryGrid\.appendChild\(imgDiv\);\n        }'
content = re.sub(js_to_remove_pattern, '', content, flags=re.DOTALL)

# Add openLightbox function
js_to_add = """
        function openLightbox(srcUrl) {
            lightboxImg.src = srcUrl;
            lightbox.classList.remove('hidden'); lightbox.classList.add('flex');
            setTimeout(() => { lightbox.classList.remove('opacity-0'); lightboxImg.classList.remove('scale-95'); lightboxImg.classList.add('scale-100'); }, 10);
        }
"""
content = content.replace("const lightboxImg = document.getElementById('lightboxImg');", "const lightboxImg = document.getElementById('lightboxImg');\n" + js_to_add)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)
