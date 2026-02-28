import os

with open('shop.html', 'r', encoding='utf-8') as f:
    html = f.read()

def inject(html_str, title, desc, price, link_href, pid):
    old_str = f"""                    <div class="flex justify-between items-start mb-2 border-b border-transparent group-hover:border-brand-dark/20 pb-2 transition-colors">
                        <div>
                            <h3 class="font-serif text-xl text-brand-dark">{title}</h3>
                            <p class="text-brand-gray text-xs mt-1">{desc}</p>
                        </div>
                        <span class="text-brand-dark text-sm">{price}</span>
                    </div>
                    <a href="{link_href}" class="inline-block text-xs font-bold uppercase tracking-widest text-brand-dark hover:text-brand-accent transition-colors">Explore</a>
                </div>"""
                
    new_str = f"""                    <div class="flex flex-col gap-3 mt-3 border-t border-brand-dark/5 pt-3">
                        <div class="flex justify-between items-center">
                            <div>
                                <h3 class="font-serif text-lg sm:text-lg text-brand-dark">{title}</h3>
                                <p class="text-brand-gray text-xs sm:text-xs mt-0.5">{desc}</p>
                            </div>
                            <span class="text-brand-dark font-serif text-lg">{price}</span>
                        </div>
                        
                        <!-- Add to Cart / Qty Stepper Container -->
                        <div class="flex items-center justify-between h-9 mt-1" data-product-id="{pid}">
                            <a href="{link_href}" class="inline-block text-[10px] sm:text-[10px] font-bold uppercase tracking-widest text-brand-dark hover:text-brand-accent transition-colors">Explore</a>
                            
                            <!-- State 1: Add to Cart Button -->
                            <button onclick="addToCart(this, '{pid}')" class="add-to-cart-btn bg-brand-light hover:bg-brand-beige border border-brand-dark/10 text-brand-dark px-4 py-2 text-[10px] font-bold uppercase tracking-widest rounded-sm transition-all shadow-sm hover:shadow hover:border-brand-dark/20 flex items-center justify-center gap-2">
                                <span class="material-icons-outlined text-[14px]">shopping_bag</span> Add
                            </button>

                            <!-- State 2: Quantity Stepper (Hidden by Default) -->
                            <div class="quantity-stepper hidden flex items-center rounded-sm bg-brand-light border border-brand-dark/10 p-1 shadow-sm transition-all hover:border-brand-dark/20 hover:shadow">
                                <button onclick="updateShopQuantity(this, '{pid}', -1)" class="w-7 h-7 sm:w-7 sm:h-7 rounded-sm flex items-center justify-center text-brand-dark/60 hover:text-brand-dark hover:bg-brand-beige transition-colors">
                                    <span class="material-icons-outlined text-[14px]">remove</span>
                                </button>
                                <span class="qty-display w-6 sm:w-8 text-center text-xs sm:text-sm font-medium text-brand-dark select-none">1</span>
                                <button onclick="updateShopQuantity(this, '{pid}', 1)" class="w-7 h-7 sm:w-7 sm:h-7 rounded-sm flex items-center justify-center text-brand-dark/60 hover:text-brand-dark hover:bg-brand-beige transition-colors">
                                    <span class="material-icons-outlined text-[14px]">add</span>
                                </button>
                            </div>
                        </div>
                    </div>
                </div>"""
                
    old_str_rn = old_str.replace('\n', '\r\n')
    ret = html_str.replace(old_str_rn, new_str)
    
    if ret == html_str:
        ret = html_str.replace(old_str, new_str)
        
    if ret == html_str:
        print(f"FAILED TO REPLACE: {title}")
    return ret

html = inject(html, "Heirloom Jaggery", "Naturally processed cane sugar", "$12.00", "product-story.html", "p1")
html = inject(html, "Wild Forest Honey", "Raw and unfiltered", "$24.00", "#", "p2")
html = inject(html, "Stone Ground Turmeric", "High curcumin content", "$15.00", "#", "p3")
html = inject(html, "Pressed Mustard Oil", "Traditional extraction method", "$18.00", "#", "p4")
html = inject(html, "Aromatic Basmati", "Aged for exceptional aroma", "$22.00", "#", "p5")
html = inject(html, "Himalayan Pink Salt", "Pure mineral-rich salt", "$9.00", "#", "p6")

js_block = """
        <!-- Shop Add to Cart Logic -->
        <script>
            const shopCartState = {};
            
            function updateCartBadge() {
                const badge = document.getElementById('nav-cart-badge');
                if (!badge) return;
                
                let totalItems = 0;
                for (let qty of Object.values(shopCartState)) {
                    totalItems += qty;
                }
                
                if (totalItems > 0) {
                    badge.textContent = totalItems;
                    badge.classList.remove('opacity-0');
                    badge.style.transform = 'scale(1.2)';
                    setTimeout(() => badge.style.transform = 'scale(1)', 150);
                } else {
                    badge.classList.add('opacity-0');
                }
            }

            function addToCart(btnElement, productId) {
                shopCartState[productId] = 1;
                
                const container = btnElement.parentElement;
                const stepper = container.querySelector('.quantity-stepper');
                const display = stepper.querySelector('.qty-display');
                
                display.textContent = 1;
                
                btnElement.classList.add('hidden');
                stepper.classList.remove('hidden');
                
                updateCartBadge();
            }
            
            function updateShopQuantity(btnElement, productId, change) {
                const currentQty = shopCartState[productId] || 0;
                const newQty = currentQty + change;
                
                const container = btnElement.closest('[data-product-id]');
                const addBtn = container.querySelector('.add-to-cart-btn');
                const stepper = container.querySelector('.quantity-stepper');
                const display = stepper.querySelector('.qty-display');
                
                if (newQty <= 0) {
                    delete shopCartState[productId];
                    stepper.classList.add('hidden');
                    addBtn.classList.remove('hidden');
                } else {
                    shopCartState[productId] = newQty;
                    display.textContent = newQty;
                }
                
                updateCartBadge();
            }
        </script>
"""

if "Shop Add to Cart Logic" not in html:
    html = html.replace('<!-- Footer -->', js_block + '\n<!-- Footer -->')

with open('shop.html', 'w', encoding='utf-8') as f:
    f.write(html)
