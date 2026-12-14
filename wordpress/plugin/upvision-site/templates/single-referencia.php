<?php
/** Reference detail: mirrors the Lovable route /referencia/$slug (dark hero, numbered chapters, quote, more references). */
if (!defined('ABSPATH')) exit;
get_header();
while (have_posts()) : the_post();
    $id = get_the_ID();
    $slug = get_post_field('post_name', $id);
    $client = (string) get_post_meta($id, 'upv_client', true) ?: get_the_title();
    $category = (string) get_post_meta($id, 'upv_service', true);
    $tag = (string) get_post_meta($id, 'upv_tag', true);
    $stats = upv_meta_json($id, 'upv_stats');
    $quote = upv_meta_json($id, 'upv_quote') ?: null;
    $full = $slug === 'ppc-reklamy-pre-x-bionic';
    $lead = $full ? upv_t('Ako sme pre prémiovú športovú značku postavili výkonnostný systém na Meta Ads a Google Ads, riadený podľa reálnej návratnosti investície.') : get_the_excerpt();
    $content = apply_filters('the_content', get_the_content());
    ?>
<main id="content" class="upvt upv-page upv-ref">
  <section class="upv-ref-hero upv-page-hero upv-tone-dark">
    <div class="upv-ref-wrap">
      <?php echo str_replace('upvt-crumbs', 'upv-crumbs', upv_breadcrumbs([upv_t('Referencie') => upv_url('/referencie/'), $client => ''])); ?>
      <p class="upv-ref-eb"><?php echo esc_html(upv_t('Referencia')); ?> · <?php echo esc_html($category); ?></p>
      <h1 class="upv-ref-h1 upv-dt"><span class="upv-line"><?php echo esc_html($full ? 'X-BIONIC:' : $client); ?></span><?php if ($full) : ?><span class="upv-line upv-hl-line"><span class="upv-hl"><?php echo upv_t('Výkon bez kompromisov'); ?></span></span><?php endif; ?></h1>
      <?php if ($lead) : ?><p class="upv-ref-lead"><?php echo esc_html($lead); ?></p><?php endif; ?>
      <div class="upv-ref-kids">
        <div class="upv-ref-meta"><span><?php echo esc_html($category); ?></span><span><?php echo esc_html($tag); ?></span></div>
        <?php if (has_post_thumbnail()) the_post_thumbnail('full', ['class' => 'upv-ref-img', 'alt' => get_the_title(), 'fetchpriority' => 'high']); ?>
        <?php if ($stats) : ?><div class="upv-ref-stats<?php echo count($stats) >= 3 ? ' upv-ref-stats-3' : ''; ?>">
          <?php foreach ($stats as $s) : ?><div class="upv-ref-stat upv-glow"><span class="upv-ref-stat-ic"><?php echo upv_stat_icon((string) ($s['l'] ?? '')); ?></span>
            <p class="upv-ref-stat-v upv-count upv-num"><?php echo esc_html((string) ($s['v'] ?? '')); ?></p><p class="upv-ref-stat-l"><?php echo esc_html((string) ($s['l'] ?? '')); ?></p></div><?php endforeach; ?>
        </div><?php endif; ?>
      </div>
    </div>
  </section>
  <section class="upv-ref-body upv-tone-white"><div class="upv-ref-wrap"><div class="upv-ref-chapters"><?php echo upv_case_study($content, $category); ?></div></div></section>
  <?php if ($quote && !empty($quote['text'])) : ?>
  <section class="upv-ref-quote upv-tone-soft"><div class="upv-ref-wrap"><figure><blockquote>„<?php echo esc_html($quote['text']); ?>“</blockquote>
    <?php if (!empty($quote['name'])) : ?><figcaption><p class="upv-ref-qn"><?php echo esc_html($quote['name']); ?></p><?php if (!empty($quote['role'])) : ?><p class="upv-ref-qr"><?php echo esc_html($quote['role']); ?></p><?php endif; ?></figcaption><?php endif; ?>
  </figure></div></section>
  <?php endif; ?>
  <section class="upv-ref-more upv-tone-dark"><div class="upv-ref-wrap">
    <div class="upv-ref-more-h"><h2><?php echo upv_t('Ďalšie referencie'); ?></h2><a class="upv-obtn upv-obtn-dark" href="<?php echo esc_url(upv_url('/referencie/')); ?>"><?php echo upv_t('Všetky referencie'); ?><?php echo upv_icon('arrow-up-right', 16); ?></a></div>
    <?php echo upv_ref_showcase($id); ?>
  </div></section>
  <?php echo upv_cta_band('Chcete podobné výsledky?'); ?>
</main>
<?php endwhile;
get_footer();
