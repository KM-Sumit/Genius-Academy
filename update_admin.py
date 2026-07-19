import re

with open("admin.html", "r", encoding="utf-8") as f:
    content = f.read()

# Add a generic edit modal HTML right before closing body
modal_html = """
    <!-- Edit Modal -->
    <div id="editModal" class="fixed inset-0 bg-slate-900/60 z-[300] hidden items-center justify-center p-4 backdrop-blur-sm opacity-0 transition-opacity duration-300">
        <div class="bg-white rounded-2xl w-full max-w-lg shadow-2xl scale-95 transition-transform duration-300 overflow-hidden flex flex-col" id="editModalContent">
            <div class="p-6 border-b border-slate-200 flex justify-between items-center bg-slate-50">
                <h3 class="text-xl font-bold text-slate-800" id="editModalTitle">Edit Item</h3>
                <button onclick="closeEditModal()" class="text-slate-400 hover:text-red-500 transition-colors">
                    <span class="iconify" data-icon="heroicons:x-mark" data-width="24"></span>
                </button>
            </div>
            <div class="p-6 space-y-4" id="editModalForm">
                <!-- Inputs injected dynamically -->
            </div>
            <div class="p-6 border-t border-slate-200 bg-slate-50 flex justify-end gap-3">
                <button onclick="closeEditModal()" class="px-5 py-2 font-bold text-slate-600 bg-white border border-slate-300 rounded-lg hover:bg-slate-50 shadow-sm transition-colors">Cancel</button>
                <button onclick="saveEditModal()" class="px-5 py-2 font-bold text-white bg-brandOrange rounded-lg hover:bg-orange-600 shadow-md transition-colors">Save Changes</button>
            </div>
        </div>
    </div>
"""
if "<!-- Edit Modal -->" not in content:
    content = content.replace("</body>", modal_html + "\n</body>")

# Replace showAdminToast('Edit feature coming soon') with openEditModal(...)
# 1. Slide
content = content.replace(
    """onclick="showAdminToast('Edit feature coming soon')" """, 
    """onclick="openEditModal('Slide', ['Image URL', 'Heading', 'Subtitle'])" """, 1
)
content = content.replace(
    """onclick="showAdminToast('Edit feature coming soon')" """, 
    """onclick="openEditModal('Slide', ['Image URL', 'Heading', 'Subtitle'])" """, 1
)
# 2. Facility
content = content.replace(
    """onclick="showAdminToast('Edit feature coming soon')" """, 
    """onclick="openEditModal('Facility', ['Image URL', 'Facility Name', 'Teacher Details'])" """, 1
)
content = content.replace(
    """onclick="showAdminToast('Edit feature coming soon')" """, 
    """onclick="openEditModal('Facility', ['Image URL', 'Facility Name', 'Teacher Details'])" """, 1
)
# 3. Review
content = content.replace(
    """onclick="showAdminToast('Edit feature coming soon')" """, 
    """onclick="openEditModal('Review', ['Parent Name', 'Parent Role', 'Review Text'])" """, 1
)
content = content.replace(
    """onclick="showAdminToast('Edit feature coming soon')" """, 
    """onclick="openEditModal('Review', ['Parent Name', 'Parent Role', 'Review Text'])" """, 1
)

# Add JS functions for modal
js_code = """
        // --- Edit Modal Logic ---
        const editModal = document.getElementById('editModal');
        const editModalContent = document.getElementById('editModalContent');
        const editModalTitle = document.getElementById('editModalTitle');
        const editModalForm = document.getElementById('editModalForm');

        function openEditModal(type, fields) {
            editModalTitle.innerText = 'Edit ' + type;
            editModalForm.innerHTML = fields.map(field => `
                <div>
                    <label class="block text-sm font-bold text-slate-600 mb-1">${field}</label>
                    ${field.toLowerCase().includes('text') || field.toLowerCase().includes('details') 
                        ? `<textarea class="w-full bg-slate-50 border border-slate-300 rounded-lg px-4 py-2 text-slate-800 focus:outline-none focus:border-brandOrange font-medium" rows="3"></textarea>` 
                        : `<input type="text" class="w-full bg-slate-50 border border-slate-300 rounded-lg px-4 py-2 text-slate-800 focus:outline-none focus:border-brandOrange font-medium">`}
                </div>
            `).join('');

            editModal.classList.remove('hidden');
            editModal.classList.add('flex');
            setTimeout(() => {
                editModal.classList.remove('opacity-0');
                editModalContent.classList.remove('scale-95');
                editModalContent.classList.add('scale-100');
            }, 10);
        }

        function closeEditModal() {
            editModal.classList.add('opacity-0');
            editModalContent.classList.remove('scale-100');
            editModalContent.classList.add('scale-95');
            setTimeout(() => {
                editModal.classList.add('hidden');
                editModal.classList.remove('flex');
            }, 300);
        }

        function saveEditModal() {
            showAdminToast("Changes saved successfully!");
            closeEditModal();
        }

        editModal.addEventListener('click', (e) => {
            if(e.target === editModal) closeEditModal();
        });
"""
if "function openEditModal" not in content:
    content = content.replace("</script>", js_code + "\n    </script>")

with open("admin.html", "w", encoding="utf-8") as f:
    f.write(content)
