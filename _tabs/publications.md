---
lang: en
layout: page
title: Publications
icon: fas fa-file-alt
order: 2
---

<div id="publications" class="tab-content">

  <section class="pub-section">
    <!-- Desktop filter tabs -->
    <ul class="filter-list">
      <li class="filter-item">
        <button class="active" data-filter-btn>All</button>
      </li>
      <li class="filter-item">
        <button data-filter-btn>Journal</button>
      </li>
      <li class="filter-item">
        <button data-filter-btn>Conference</button>
      </li>
      <li class="filter-item">
        <button data-filter-btn>Preprint</button>
      </li>
    </ul>
    <!-- Publication cards (auto-generated from _data/publications.yml) -->
    <ul class="pub-list">
      {% assign sorted_pubs = site.data.publications | sort: "date" | reverse %}
      {% for pub in sorted_pubs %}
      <li class="pub-card active{% unless pub.url %} pub-card--static{% endunless %}" data-filter-item data-category="{{ pub.category }}">
        {% if pub.url %}<a href="{{ pub.url }}" target="_blank" rel="noopener">{% else %}<div>{% endif %}
          {% if pub.image %}
          <figure class="pub-img">
            <div class="pub-icon-box">
              <i class="fas fa-eye"></i>
            </div>
            <img src="{{ pub.image }}" alt="{{ pub.title }}" loading="lazy">
          </figure>
          {% else %}
          <!-- No image (e.g. a talk or poster): typographic tile instead -->
          <figure class="pub-img pub-tile pub-tile--{{ pub.type | default: 'talk' | downcase }}">
            <span class="pub-tile-type">{{ pub.type | default: "Presentation" }}</span>
            <span class="pub-tile-event">{{ pub.event_short | default: pub.venue }}</span>
            <span class="pub-tile-meta">{{ pub.location }}<br>{{ pub.dates }}</span>
          </figure>
          {% endif %}
          <h3 class="pub-title"><b>{{ pub.title }}</b></h3>
          <p class="pub-authors">
            {%- for author in pub.authors -%}
              {%- if forloop.index0 == pub.me -%}<u>{{ author }}</u>{%- else -%}{{ author }}{%- endif -%}
              {%- if pub.equal contains forloop.index0 -%}*{%- endif -%}
              {%- unless forloop.last -%}, {% endunless -%}
            {%- endfor -%}
          </p>
          <p class="pub-venue">{{ pub.venue }}</p>
        {% if pub.url %}</a>{% else %}</div>{% endif %}
      </li>
      {% endfor %}
    </ul>

    {% assign equal_pubs = site.data.publications | where_exp: "pub", "pub.equal" %}
    {% if equal_pubs.size > 0 %}
    <p class="pub-note">* Equal contribution</p>
    {% endif %}

  </section>
</div>

<script src="/assets/js/publications.js"></script>


