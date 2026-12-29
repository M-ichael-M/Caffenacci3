(function () {
        var lang = 'en';
        try {
          var path = location.pathname.replace(/\/+$/, '');
          var stored = localStorage.getItem('caffenacci_ui_lang');
          if (path === '/en') {
            lang = 'en';
          } else if (!location.hash && path === '') {
            lang = 'pl'; // landing PL
          } else if (stored === 'pl' || stored === 'en') {
            lang = stored;
          } else {
            var pref = (navigator.languages && navigator.languages[0]) || navigator.language || '';
            if (pref.toLowerCase().indexOf('pl') === 0) lang = 'pl';
          }
        } catch (e) {}
        document.documentElement.lang = lang;
      })();
