import os
import re

header_template = """    <!-- Header -->
    <header style="font-family: 'Jost', sans-serif;" class="w-full px-8 py-5 flex items-center justify-between border-b border-[#2a3d34]/5 bg-[#fdfbf7] sticky top-0 z-50 transition-colors duration-300">
        <div class="flex items-center gap-12">
            <!-- Logo -->
            <a href="index.html" class="flex items-center">
                <img src="Clean Roots LOGO.png" alt="Clean Roots Logo" class="h-[44px] w-auto object-contain">
            </a>
            
            <!-- Navigation -->
            <nav class="hidden md:flex items-center gap-8">
                <a href="shop.html" class="text-xs font-semibold uppercase tracking-widest {shop_class} hover:text-[#eeb430] transition-colors pb-1 border-b {shop_border}">Shop</a>
                <a href="philosophy.html" class="text-xs font-semibold uppercase tracking-widest {story_class} hover:text-[#eeb430] transition-colors pb-1 border-b {story_border}">Our Story</a>
                <a href="farming.html" class="text-xs font-semibold uppercase tracking-widest {farming_class} hover:text-[#eeb430] transition-colors pb-1 border-b {farming_border}">Farming</a>
                <a href="article.html" class="text-xs font-semibold uppercase tracking-widest {journal_class} hover:text-[#eeb430] transition-colors pb-1 border-b {journal_border}">Journal</a>
                <a href="#" class="text-xs font-semibold uppercase tracking-widest {learn_class} hover:text-[#eeb430] transition-colors pb-1 border-b {learn_border}">Learn</a>
                <a href="#" class="text-xs font-semibold uppercase tracking-widest {contact_class} hover:text-[#eeb430] transition-colors pb-1 border-b {contact_border}">Contact</a>
            </nav>
        </div>

        <div class="flex items-center gap-6">
            <!-- Search Bar -->
            <div class="hidden lg:flex items-center bg-[#2a3d34]/5 rounded-full px-4 py-1.5 w-72 border border-transparent focus-within:border-[#eeb430]/30 transition-colors">
                <span class="material-icons-outlined text-[#8c8c8c] text-sm mr-2 flex-shrink-0">search</span>
                <input type="text" placeholder="Search" class="bg-transparent border-none text-xs text-[#2a3d34] w-full focus:ring-0 p-0 placeholder:text-[#8c8c8c] focus:outline-none">
            </div>

            <!-- Icons -->
            <div class="flex items-center gap-4 text-[#2a3d34]">
                <a href="cart.html" id="nav-cart-icon" class="relative hover:text-[#eeb430] transition-colors flex items-center justify-center p-1">
                    <span class="material-icons-outlined">shopping_bag</span>
                    <!-- Notification Dot -->
                    <span id="nav-cart-badge" class="absolute top-[4px] right-[2px] w-4 h-4 bg-[#eeb430] rounded-full text-[9px] text-white flex items-center justify-center font-bold opacity-0 transition-opacity">0</span>
                </a>
                <button class="hover:text-[#eeb430] transition-colors hidden sm:flex items-center justify-center p-1">
                    <span class="material-icons-outlined">person_outline</span>
                </button>
            </div>
            
            <!-- Mobile Menu Toggle -->
            <button id="mobile-menu-btn" aria-expanded="false" aria-label="Toggle mobile menu" class="md:hidden text-[#2a3d34] flex items-center justify-center p-2 -mr-2 hover:text-[#eeb430] transition-colors">
                <span class="material-icons-outlined">menu</span>
            </button>
        </div>

        <!-- Mobile Navigation Drawer -->
        <div id="mobile-menu" class="fixed top-[85px] left-0 right-0 bottom-0 z-40 bg-[#fdfbf7] border-t border-[#2a3d34]/5 md:hidden transition-all duration-300 ease-in-out opacity-0 pointer-events-none translate-y-4 flex flex-col" style="overflow-y: auto; height: calc(100vh - 85px);">
            <nav class="flex flex-col px-8 pt-8 pb-32 gap-3 h-full overflow-y-auto">
                <a href="shop.html" class="flex items-center py-3 text-sm font-semibold uppercase tracking-widest text-[#2a3d34] hover:text-[#eeb430] transition-colors">Shop</a>
                <a href="philosophy.html" class="flex items-center py-3 text-sm font-semibold uppercase tracking-widest text-[#2a3d34] hover:text-[#eeb430] transition-colors">Our Story</a>
                <a href="farming.html" class="flex items-center py-3 text-sm font-semibold uppercase tracking-widest text-[#2a3d34] hover:text-[#eeb430] transition-colors">Farming</a>
                <a href="article.html" class="flex items-center py-3 text-sm font-semibold uppercase tracking-widest text-[#2a3d34] hover:text-[#eeb430] transition-colors">Journal</a>
                <a href="#" class="flex items-center py-3 text-sm font-semibold uppercase tracking-widest text-[#2a3d34] hover:text-[#eeb430] transition-colors">Learn</a>
                <a href="#" class="flex items-center py-3 text-sm font-semibold uppercase tracking-widest text-[#2a3d34] hover:text-[#eeb430] transition-colors">Contact</a>
                <div class="h-px w-full bg-[#2a3d34]/5 my-4"></div>
                <button class="flex items-center justify-center gap-2 bg-[#2a3d34]/5 py-4 rounded-sm text-xs font-bold uppercase tracking-widest text-[#2a3d34]">
                    <span class="material-icons-outlined text-base">person_outline</span> Account
                </button>
            </nav>
        </div>
        
        <!-- Mobile Menu JS Toggle -->
        <script>
            document.addEventListener('DOMContentLoaded', () => {{
                const btn = document.getElementById('mobile-menu-btn');
                const menu = document.getElementById('mobile-menu');
                const icon = btn ? btn.querySelector('span') : null;
                
                if (btn && menu && icon) {{
                    btn.addEventListener('click', (e) => {{
                        e.preventDefault();
                        const isClosed = menu.classList.contains('opacity-0');
                        if (isClosed) {{
                            menu.classList.remove('opacity-0', 'pointer-events-none', 'translate-y-4');
                            menu.classList.add('opacity-100', 'pointer-events-auto', 'translate-y-0');
                            icon.textContent = 'close';
                            btn.setAttribute('aria-expanded', 'true');
                            document.body.style.overflow = 'hidden';
                            // Lock mobile Safari
                            document.body.style.position = 'fixed';
                            document.body.style.width = '100%';
                        }} else {{
                            menu.classList.add('opacity-0', 'pointer-events-none', 'translate-y-4');
                            menu.classList.remove('opacity-100', 'pointer-events-auto', 'translate-y-0');
                            icon.textContent = 'menu';
                            btn.setAttribute('aria-expanded', 'false');
                            document.body.style.overflow = '';
                            document.body.style.position = '';
                            document.body.style.width = '';
                        }}
                    }});
                }}
            }});
        </script>
    </header>"""

def get_header(active_page):
    active_class = "text-[#2a3d34]"
    inactive_class = "text-[#8c8c8c]"
    active_border = "border-[#2a3d34]"
    inactive_border = "border-transparent"
    
    return header_template.format(
        shop_class=active_class if active_page == 'shop' else inactive_class,
        shop_border=active_border if active_page == 'shop' else inactive_border,
        story_class=active_class if active_page == 'story' else inactive_class,
        story_border=active_border if active_page == 'story' else inactive_border,
        farming_class=active_class if active_page == 'farming' else inactive_class,
        farming_border=active_border if active_page == 'farming' else inactive_border,
        journal_class=active_class if active_page == 'journal' else inactive_class,
        journal_border=active_border if active_page == 'journal' else inactive_border,
        learn_class=active_class if active_page == 'learn' else inactive_class,
        learn_border=active_border if active_page == 'learn' else inactive_border,
        contact_class=active_class if active_page == 'contact' else inactive_class,
        contact_border=active_border if active_page == 'contact' else inactive_border
    )

files = [
    ('shop.html', 'shop'),
    ('index.html', 'none'),
    ('philosophy.html', 'story'),
    ('golden-soul.html', 'story'),
    ('farming.html', 'farming'),
    ('article.html', 'journal'),
    ('product-story.html', 'shop'), # Mark shop mostly active for product detail
    ('cart.html', 'none')
]

for filename, active_page in files:
    filepath = filename
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # We match either <header... or <nav... up to their respective closing tags.
    # We only replace the FIRST occurrence.
    pattern = re.compile(r'(<!--\s*Header\s*-->\s*)?(<header[\s\S]*?</header>|<nav\b[^>]*?(fixed|sticky)[\s\S]*?</nav>)', re.IGNORECASE)
    
    def replacer(match):
        return get_header(active_page)

    new_content = pattern.sub(replacer, content, count=1)
    
    # If font 'Jost' is not loaded, inject link
    jost_link = '<link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500;600&display=swap" rel="stylesheet">'
    if 'family=Jost' not in new_content:
        new_content = new_content.replace('</head>', f'    {jost_link}\n</head>')

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print(f"Updated {filename}")
