import re

# --- INDEX.HTML ---
with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Replace Hero Slider with a single slide containing the requested image
# Remove existing slides, arrows, and dots
hero_pattern = re.compile(r'<div id="slider".*?<div class="absolute bottom-0 left-0', re.DOTALL)
new_hero = """<div id="slider" class="relative w-full h-full overflow-hidden">
            <div class="slide active">
                <img src="images/media__1784448127015.png" class="w-full h-full object-cover">
                <div class="absolute inset-0 bg-gradient-to-t from-slate-900 via-slate-900/50 to-transparent flex flex-col justify-end items-center pb-40 text-center px-4">
                    <h2 class="text-4xl md:text-6xl font-bold text-white mb-4 drop-shadow-lg">Where Every Child is a <span class="text-brandOrange">Genius</span></h2>
                </div>
            </div>
        </div>
        <div class="absolute bottom-0 left-0"""
content = re.sub(hero_pattern, new_hero, content)

# 2. Add Mobile Menu JS to index.html
mobile_js = """
        // Mobile Menu Logic
        const mobileMenuBtn = document.getElementById('mobileMenuBtn');
        const closeMobileMenuBtn = document.getElementById('closeMobileMenuBtn');
        const mobileMenuOverlay = document.getElementById('mobileMenuOverlay');
        const mobileMenuPanel = document.getElementById('mobileMenuPanel');
        
        function openMobileMenu() {
            mobileMenuOverlay.classList.remove('hidden');
            setTimeout(() => {
                mobileMenuOverlay.classList.remove('opacity-0');
                mobileMenuPanel.classList.remove('translate-x-full');
            }, 10);
        }
        
        function closeMobileMenu() {
            mobileMenuOverlay.classList.add('opacity-0');
            mobileMenuPanel.classList.add('translate-x-full');
            setTimeout(() => {
                mobileMenuOverlay.classList.add('hidden');
            }, 300);
        }

        if(mobileMenuBtn) mobileMenuBtn.addEventListener('click', openMobileMenu);
        if(closeMobileMenuBtn) closeMobileMenuBtn.addEventListener('click', closeMobileMenu);
        if(mobileMenuOverlay) mobileMenuOverlay.addEventListener('click', closeMobileMenu);
        
        document.querySelectorAll('.mobile-link').forEach(link => {
            link.addEventListener('click', closeMobileMenu);
        });

"""
# insert before document.getElementById('closeLightbox').addEventListener...
if 'openMobileMenu()' not in content:
    content = content.replace("document.getElementById('closeLightbox')", mobile_js + "document.getElementById('closeLightbox')")

# The slider JS will throw errors since slides > 1 is assumed or nextSlide doesn't exist, let's fix slider JS
slider_js_pattern = re.compile(r'const slides = document\.querySelectorAll\(\'\.slide\'\);.*?startSlider\(\);', re.DOTALL)
content = re.sub(slider_js_pattern, '', content)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)


# --- ADMIN.HTML ---
# Let's verify admin.html hamburger menu.
# The button in admin.html header is: 
# <button id="openSidebarBtn" class="lg:hidden text-slate-500 hover:text-slate-800"><span class="iconify" data-icon="heroicons:bars-3" data-width="24"></span></button>
# The JS exists: document.getElementById('openSidebarBtn').addEventListener('click', toggleSidebar);
# So it should work. Let me check if toggleSidebar is robust.
# Let's ensure admin/index.html is synced.
import shutil
shutil.copy("admin.html", "admin/index.html")

