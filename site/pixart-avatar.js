(() => {
  const script = document.currentScript
  const key = 'pixart-avatar-gizli'
  const tag = 'pixart-avatar'
  class PixartAvatar extends HTMLElement {
    static observedAttributes = ['src', 'alt', 'data-demo']
    constructor() {
      super()
      this.attachShadow({mode:'open'}).innerHTML = `
        <style>
          :host { all:initial }
          aside { position:fixed; right:max(16px,env(safe-area-inset-right)); bottom:max(16px,env(safe-area-inset-bottom));
            z-index:9999; display:grid; justify-items:end; gap:4px; pointer-events:none; direction:ltr }
          [hidden] { display:none }
          img,svg { width:clamp(96px,16vw,152px); aspect-ratio:1; object-fit:contain; border-radius:50%;
            background:#f7e6cb; box-shadow:0 4px 18px #3b251829 }
          button { pointer-events:auto; border:1px solid #fff; border-radius:24px; padding:0 14px;
            min-height:44px; color:white; background:#39261d; cursor:pointer; font:600 14px system-ui }
          button:focus-visible { outline:3px solid #00749c; outline-offset:3px }
        </style>
        <aside hidden aria-label="Pixart">
          <div></div><button type="button"></button>
        </aside>`
      this.panel = this.shadowRoot.querySelector('aside')
      this.frame = this.panel.querySelector('div')
      this.button = this.panel.querySelector('button')
      this.button.onclick = () => {
        this.togglePortrait(!this.frame.hidden)
        try { localStorage.setItem(key,String(this.frame.hidden)) } catch {}
      }
    }
    togglePortrait(hidden) {
      this.frame.hidden = hidden
      this.button.textContent = hidden ? 'Avatarı göster' : 'Avatarı gizle'
      this.button.setAttribute('aria-expanded',String(!hidden))
    }
    connectedCallback() {
      let hidden = false
      try { hidden = localStorage.getItem(key) === 'true' } catch {}
      this.togglePortrait(hidden)
      this.loadPortrait()
    }
    attributeChangedCallback() {
      if (this.isConnected) this.loadPortrait()
    }
    loadPortrait() {
      const img = new Image()
      const src = this.getAttribute('src')
      this.frame.replaceChildren(img)
      this.panel.hidden = true
      img.alt = this.getAttribute('alt') ?? 'Pixart karakteri'
      img.referrerPolicy = 'no-referrer'
      img.onload = () => { if (img.parentNode === this.frame) this.panel.hidden = false }
      img.onerror = () => {
        if (img.parentNode !== this.frame || !this.hasAttribute('data-demo')) return
        this.frame.innerHTML = `<svg role="img" viewBox="0 0 120 120">
          <defs><radialGradient id="kil" cx=".35" cy=".25">
            <stop stop-color="#ffce96"/><stop offset="1" stop-color="#c8784e"/>
          </radialGradient></defs>
          <ellipse cx="60" cy="122" rx="43" ry="33" fill="#355755"/>
          <rect x="22" y="19" width="76" height="80" rx="36" fill="url(#kil)"/>
          <path fill="#44281c" d="M20 60Q10 10 54 12Q112 5 99 60Q79 55 74 34Q54 51 20 60"/>
          <g fill="#38231b"><circle cx="45" cy="62" r="5"/><circle cx="75" cy="62" r="5"/></g>
          <path d="M49 78Q60 89 71 78" fill="none" stroke="#632e22" stroke-width="4" stroke-linecap="round"/>
        </svg>`
        this.frame.firstChild.setAttribute('aria-label','Örnek kil karakter')
        this.panel.hidden = false
      }
      if (src) img.src = src
    }
  }
  if (!customElements.get(tag)) customElements.define(tag,PixartAvatar)
  if (script?.dataset.src) {
    const avatar = document.createElement(tag)
    avatar.setAttribute('src',script.dataset.src)
    if (script.hasAttribute('data-alt')) avatar.setAttribute('alt',script.dataset.alt)
    const mount = () => document.body.append(avatar)
    if (document.body) mount()
    else document.addEventListener('DOMContentLoaded',mount,{once:true})
  }
})()
