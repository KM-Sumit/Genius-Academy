import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Fix hero section clipping and dots clickability
content = content.replace(
    '<section class="relative h-screen min-h-[600px] w-full overflow-hidden" id="hero">',
    '<section class="relative h-screen min-h-[600px] w-full" id="hero">'
)

content = content.replace(
    '<div id="slider" class="relative w-full h-full">',
    '<div id="slider" class="relative w-full h-full overflow-hidden">'
)

content = content.replace(
    '<div class="absolute bottom-32 left-0 right-0 z-20 flex justify-center gap-3" id="sliderDots">',
    '<div class="absolute bottom-32 left-0 right-0 z-[40] flex justify-center gap-3 pointer-events-auto" id="sliderDots">'
)

content = content.replace(
    '<div class="absolute bottom-0 left-0 w-full z-20 translate-y-1/2 px-4 flex justify-center">',
    '<div class="absolute bottom-0 left-0 w-full z-[35] translate-y-1/2 px-4 flex justify-center pointer-events-none">'
)

content = content.replace(
    '<div class="glass max-w-4xl w-full p-6 md:p-8 rounded-3xl text-center shadow-xl flex flex-col md:flex-row items-center justify-between gap-6 border-slate-200">',
    '<div class="glass max-w-4xl w-full p-6 md:p-8 rounded-3xl text-center shadow-xl flex flex-col md:flex-row items-center justify-between gap-6 border-slate-200 pointer-events-auto">'
)

# 2. Add Recruitment section if missing
recruitment_html = """
    <!-- Recruitment Section -->
    <section id="recruitment" class="py-20 px-4 bg-orange-50 border-y border-orange-100 relative">
        <div class="max-w-4xl mx-auto text-center fade-in-up">
            <span class="bg-white text-brandOrange border border-orange-200 px-4 py-1.5 rounded-full text-sm font-bold tracking-wide uppercase mb-4 inline-block">We Are Hiring</span>
            <h2 class="text-3xl md:text-5xl font-bold text-slate-800 mb-6">Join Our Teaching Team</h2>
            <p class="text-slate-600 text-lg mb-8 font-medium">We are always looking for passionate and qualified educators to join The Genius Academy. If you love teaching and want to make a difference, apply today!</p>
            
            <div class="bg-white rounded-2xl p-8 shadow-md border border-slate-100 text-left">
                <h3 class="text-xl font-bold text-slate-800 mb-4">Current Openings</h3>
                <ul class="space-y-3 mb-8">
                    <li class="flex items-center gap-3 text-slate-600 font-medium"><span class="iconify text-brandOrange" data-icon="heroicons:check-circle-solid"></span> Mathematics Teacher (TGT)</li>
                    <li class="flex items-center gap-3 text-slate-600 font-medium"><span class="iconify text-brandOrange" data-icon="heroicons:check-circle-solid"></span> Science Teacher (PGT)</li>
                    <li class="flex items-center gap-3 text-slate-600 font-medium"><span class="iconify text-brandOrange" data-icon="heroicons:check-circle-solid"></span> Hostel Warden (Female)</li>
                </ul>
                <form class="space-y-4" onsubmit="event.preventDefault(); showToast('Application Sent Successfully!'); this.reset();">
                    <div class="grid md:grid-cols-2 gap-4">
                        <input type="text" required class="w-full bg-slate-50 border border-slate-200 rounded-xl px-4 py-3 text-sm text-slate-800 font-medium" placeholder="Full Name">
                        <input type="tel" required class="w-full bg-slate-50 border border-slate-200 rounded-xl px-4 py-3 text-sm text-slate-800 font-medium" placeholder="Phone Number">
                    </div>
                    <select class="w-full bg-slate-50 border border-slate-200 rounded-xl px-4 py-3 text-sm text-slate-800 font-medium">
                        <option>Select Position Applying For</option>
                        <option>Mathematics Teacher (TGT)</option>
                        <option>Science Teacher (PGT)</option>
                        <option>Hostel Warden</option>
                        <option>Other</option>
                    </select>
                    <button type="submit" class="w-full bg-brandOrange text-white font-bold py-3 rounded-xl shadow-md hover:bg-orange-600 transition-colors">Submit Application</button>
                </form>
            </div>
        </div>
    </section>
"""

# Insert before Gallery section
if 'id="recruitment"' not in content:
    content = content.replace('<!-- Gallery Section -->', recruitment_html + '\n    <!-- Gallery Section -->')


with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)
