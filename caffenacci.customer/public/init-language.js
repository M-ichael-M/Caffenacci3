// Ustaw język przed pierwszym renderem. Strony kawiarni zarządzają nim osobno;
      // strona główna i listingi biorą język z URL-a (/en/…), nie z przeglądarki.
      (function () {
        try {
          var p = location.pathname;
          if (/^\/(kawiarnia|cafe|preview)\//.test(p)) return;
          if (/^\/en(\/|$)/.test(p)) { document.documentElement.lang = 'en'; return; }
          if (p === '/' || /^\/kawiarnie\//.test(p)) { document.documentElement.lang = 'pl'; return; }
          var s = localStorage.getItem('caffenacci_site_lang');
          var l = (navigator.languages && navigator.languages[0]) || navigator.language || '';
          document.documentElement.lang = s === 'pl' || s === 'en' ? s : /^pl(-|$)/i.test(l) ? 'pl' : 'en';
        } catch (e) {}
      })();
