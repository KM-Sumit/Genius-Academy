import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update Map Address
old_address = '<p class="text-slate-600 text-sm font-medium">Bhopal-Indore Highway, Sehore, MP</p>'
new_address = '<a href="https://maps.google.com/?q=The+Genius+Academy+%26+Hostel+Sehore,+Galla+Mandi+Rd,+saylo+chauraha,+Sehore,+Madhya+Pradesh+466001" target="_blank" class="text-brandOrange hover:underline text-sm font-medium">The Genius Academy & Hostel Sehore, Galla Mandi Rd, saylo chauraha, Sehore, Madhya Pradesh 466001</a>'
content = content.replace(old_address, new_address)

# 2. Update Phone Number
old_phone = '<p class="text-slate-600 text-sm font-medium">+91 98765 43210</p>'
new_phone = '<p class="text-slate-600 text-sm font-medium">06269570682</p>'
content = content.replace(old_phone, new_phone)

# 3. Update Instagram link
content = re.sub(
    r'<a href="#"( class="flex items-center gap-3 bg-white hover:bg-slate-50 border border-slate-200 px-4 py-3 rounded-xl transition-colors shadow-sm group">.*?<span class="text-slate-700 text-sm font-bold group-hover:text-pink-500 transition-colors">Follow on Instagram</span>\s*</a>)',
    r'<a href="https://www.instagram.com/thegeniusacademy_1?igsh=d3E4bXJoejM2dm50" target="_blank"\1',
    content,
    flags=re.DOTALL
)

# 4. Update Slider Image 1
content = re.sub(
    r'<img src="https://picsum\.photos/seed/school1/1920/1080" class="w-full h-full object-cover">',
    r'<img src="hero-slide.jpg" onerror="this.src=\'https://picsum.photos/seed/school1/1920/1080\'" class="w-full h-full object-cover">',
    content
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

