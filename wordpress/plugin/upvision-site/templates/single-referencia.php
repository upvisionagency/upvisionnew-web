<?php
if (!defined('ABSPATH')) exit;
get_header();
while (have_posts()) : the_post(); $id = get_the_ID(); ?>
<main id="content" class="upvt upv-page">
  <article>
    <header class="upvt-art-head upv-tone-light">
      <div class="upvt-wrap upvt-narrow">
        <?php echo upv_breadcrumbs(['Referencie' => home_url('/referencie'), get_the_title() => '']); ?>
        <p class="upvt-kicker"><?php echo esc_html((string) get_post_meta($id, 'upv_service', true)); ?></p>
        <h1 class="upvt-display"><?php the_title(); ?></h1>
        <?php if (has_excerpt()) : ?><p class="upvt-lead"><?php echo esc_html(get_the_excerpt()); ?></p><?php endif; ?>
      </div>
      <?php if (has_post_thumbnail()) : ?><div class="upvt-wrap upvt-wide"><?php the_post_thumbnail('full', ['class' => 'upvt-hero-img', 'alt' => '', 'fetchpriority' => 'high']); ?></div><?php endif; ?>
    </header>
    <section class="upvt-sec upvt-art-body upv-tone-light"><div class="upvt-wrap"><div class="upvt-prose"><?php the_content(); ?></div></div></section>
  </article>
  <?php echo upv_cta_band('Chcete podobné výsledky?', 'Povedzte nám, čo chcete dosiahnuť, a navrhneme vám konkrétny postup.'); ?>
</main>
<?php endwhile;
get_footer();
