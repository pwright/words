# What is Skupper?


<div class="skupper-widget" style="font-family: sans-serif; border-left: 4px solid #005fcc; padding: 20px; background: #fff; margin: 20px 0; border-radius: 4px; box-shadow: 0 2px 5px rgba(0,0,0,0.05);">
    <div style="font-size: 1.1rem; line-height: 1.6; color: #333;">
        A cloud-native service interconnect, whose mission is to enable universal <select style="border:none; border-bottom: 2px dashed #005fcc; color: #005fcc; font-weight: bold; font-size: inherit; cursor: pointer; background: transparent; padding: 0 2px;"><option value="composability">composability</option><option value="reachability">reachability</option><option value="connectivity">connectivity</option><option value="fluidity">fluidity</option><option value="access">access</option></select> for distributed applications.
    </div>
    <div class="def-box" style="margin-top: 15px; padding: 12px; background: #f4f7fa; color: #555; font-style: italic; border-radius: 4px; font-size: 0.95rem; min-height: 40px; display:flex; align-items:center;">
        </div>
    <script>
        (function() {
            var currentScript = document.currentScript;
            var widget = currentScript.parentElement;
            var select = widget.querySelector('select');
            var display = widget.querySelector('.def-box');
            var defs = {"composability": "Implies that Skupper allows developers to build complex systems out of scattered parts easily, transforming the network into a creative canvas.", "reachability": "A precise networking term focusing on the fundamental ability to establish contact across different environments without routing failures.", "connectivity": "The industry standard term that removes ambiguity, emphasizing robust and stable links between services.", "fluidity": "A \"humane\" computing term suggesting that data and requests flow like water, unblocked by artificial walls or borders.", "access": "Focuses on the functional end result: ensuring services can simply get to the data they need, regardless of location."};
            function update() {
                display.style.opacity = '0.5';
                setTimeout(function() {
                    display.innerText = defs[select.value] || "";
                    display.style.opacity = '1';
                }, 150);
            }
            select.addEventListener('change', update);
            update();
        })();
    </script>
</div>


This involves routing traffic at the application layer rather than the network layer, allowing organizations to securely join Kubernetes clusters, VMs, and bare metal systems into a single, manageable topology.