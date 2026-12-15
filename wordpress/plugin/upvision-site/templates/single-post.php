<?php
if (!defined('ABSPATH')) exit;
get_header();
while (have_posts()) : the_post();
    $id = get_the_ID();
    $topics = upv_topics($id);
    $content = apply_filters('the_content', get_the_content());
    ?>
<main id="content" class="upvt upv-page">
  <article>
    <header class="upvt-art-head upv-tone-light">
      <div class="upvt-wrap upvt-narrow">
        <?php echo upv_breadcrumbs([upv_t('Tipy') => upv_url('/tipy/'), upv_t($topics[0] ?? 'Článok') => '']); ?>
        <p class="upvt-kicker"><?php echo esc_html(implode(' · ', $topics)); ?></p>
        <h1 class="upvt-display"><?php the_title(); ?></h1>
        <div class="upvt-art-meta">
          <span class="upvt-initials" aria-hidden="true">AŠ</span>
          <div><p class="upvt-art-author"><?php echo esc_html(UPV_AUTHOR); ?>, <?php echo esc_html(upv_t('Social media manažérka')); ?> UPVISION</p><p><?php echo upv_t('Publikované'); ?> <?php echo esc_html(upv_date($id)); ?> · <?php echo upv_minutes($id); ?> <?php echo upv_t('min čítania'); ?></p></div>
        </div>
      </div>
      <?php if (has_post_thumbnail()) : ?><div class="upvt-wrap upvt-wide"><?php the_post_thumbnail('full', ['class' => 'upvt-hero-img', 'alt' => '', 'fetchpriority' => 'high']); ?></div><?php endif; ?>
    </header>
    <section class="upvt-sec upvt-art-body upv-tone-light">
      <div class="upvt-wrap"><div class="upvt-art-col"><?php echo upv_article_body($content); ?></div></div>
    </section>
  </article>
  <?php echo upv_article_links($id); ?>
  <?php $related = get_posts(['numberposts' => 3, 'post__not_in' => [$id], 'category__in' => wp_get_post_categories($id), 'fields' => 'ids']);
  if (count($related) < 3) $related = array_merge($related, get_posts(['numberposts' => 3 - count($related), 'post__not_in' => array_merge([$id], $related), 'fields' => 'ids']));
  if ($related) : ?>
  <section class="upvt-sec upvt-white upv-tone-white">
    <div class="upvt-wrap"><h2 class="upvt-h2 upvt-mb"><?php echo upv_t('Mohlo by vás zaujímať'); ?></h2>
      <div class="upvt-grid"><?php foreach ($related as $r) echo upv_article_card($r); ?></div></div>
  </section>
  <?php endif; ?>
  <?php echo upv_cta_band('Chcete, aby sme sa pozreli na vaše kampane?', 'Povedzte nám, čo chcete dosiahnuť, a navrhneme vám konkrétny postup.'); ?>
</main>
<?php endwhile;
get_footer();
