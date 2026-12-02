#!/usr/bin/env python3
"""Build Telegram themes from existing doodles; no renderer or network needed.

Palette keys: desktop-app/lib_ui/ui/colors.palette (tdesktop's UI submodule),
retrieved 2026-12-02. Android: DrKLO/Telegram Theme.java/getThemeFileValues.
Desktop uses #RRGGBB[AA]; Android uses signed ARGB. WPS starts a binary image.
"""
from pathlib import Path
import io
import re
import zipfile

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    raise SystemExit("Pillow required: run .venv/bin/python tools/themes.py")

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out"
THEMES = {
    'kover': dict(name='Ковёр', bg='#102d22', panel='#173b2d', hover='#28513b',
                  fg='#fbf6e9', muted='#b6c8b6', accent='#f6d26b', onaccent='#2b1d14',
                  incoming='#224936', outgoing='#0f5c34', pattern='#65804a', red='#ef7778', gold='#e3a81a'),
    'ichigi': dict(name='Ичиги', bg='#2b181d', panel='#3a2529', hover='#57353b',
                   fg='#fbf6e9', muted='#d0b6ae', accent='#59d8c6', onaccent='#182c28',
                   incoming='#4a2e33', outgoing='#155348', pattern='#84564b', red='#ff8588', gold='#f6d26b'),
    'katyk': dict(name='Катык', bg='#fbf6e9', panel='#fffdf6', hover='#ede4ce',
                  fg='#2b1d14', muted='#716454', accent='#0f5c34', onaccent='#fbf6e9',
                  incoming='#fffdf6', outgoing='#dcebd6', pattern='#dfd2b0', red='#b52330', gold='#b07c0a'),
}

# Remaining upstream keys are bound to these explicit semantic colours below.
DESKTOP_KEYS = """
windowBg windowFg windowBgOver windowBgRipple windowFgOver windowSubTextFg
windowSubTextFgOver windowBoldFg windowBoldFgOver windowBgActive windowFgActive windowActiveTextFg
windowShadowFg windowShadowFgFallback shadowFg slideFadeOutBg slideFadeOutShadowFg imageBg
imageBgTransparent activeButtonBg activeButtonBgOver activeButtonBgRipple activeButtonFg activeButtonFgOver
activeButtonSecondaryFg activeButtonSecondaryFgOver activeLineFg activeLineFgError lightButtonBg lightButtonBgOver
lightButtonBgRipple lightButtonFg lightButtonFgOver attentionButtonFg attentionButtonFgOver attentionButtonBgOver
attentionButtonBgRipple menuBg menuBgOver menuBgRipple menuIconFg menuIconFgOver
menuSubmenuArrowFg menuFgDisabled menuSeparatorFg scrollBarBg scrollBarBgOver scrollBg
scrollBgOver smallCloseIconFg smallCloseIconFgOver radialFg radialBg placeholderFg
placeholderFgActive inputBorderFg filterInputBorderFg filterInputActiveBg filterInputInactiveBg checkboxFg
botKbBg botKbDownBg botKbColor botKbPrimaryBg botKbDangerBg botKbSuccessBg
botKbInlinePrimaryBg botKbInlineDangerBg botKbInlineSuccessBg sliderBgInactive sliderBgActive tooltipBg
tooltipFg tooltipBorderFg titleShadow titleBg titleBgActive titleButtonBg
titleButtonFg titleButtonBgOver titleButtonFgOver titleButtonBgActive titleButtonFgActive titleButtonBgActiveOver
titleButtonFgActiveOver titleButtonCloseBg titleButtonCloseFg titleButtonCloseBgOver titleButtonCloseFgOver titleButtonCloseBgActive
titleButtonCloseFgActive titleButtonCloseBgActiveOver titleButtonCloseFgActiveOver titleFg titleFgActive trayCounterBg
trayCounterBgMute trayCounterFg trayCounterBgMacInvert trayCounterFgMacInvert layerBg cancelIconFg
cancelIconFgOver boxBg boxTextFg boxTextFgGood secretChatFg boxTextFgError
boxTitleFg boxSearchBg boxTitleAdditionalFg boxTitleCloseFg boxTitleCloseFgOver boxDividerBg
boxDividerFg paymentsTipActive membersAboutLimitFg contactsBg contactsBgOver contactsNameFg
contactsStatusFg contactsStatusFgOver contactsStatusFgOnline photoCropFadeBg photoCropPointFg callArrowFg
callArrowMissedFg introBg introTitleFg introDescriptionFg introCoverTopBg introCoverBottomBg
introCoverIconsFg introCoverPlaneTrace introCoverPlaneInner introCoverPlaneOuter introCoverPlaneTop dialogsMenuIconFg
dialogsMenuIconFgOver dialogsBg dialogsNameFg dialogsChatIconFg dialogsDateFg dialogsTextFg
dialogsTextFgService dialogsDraftFg dialogsVerifiedIconBg dialogsVerifiedIconFg dialogsSendingIconFg dialogsSentIconFg
dialogsUnreadBg dialogsUnreadBgMuted dialogsUnreadFg dialogsArchiveFg dialogsOnlineBadgeFg dialogsScamFg
dialogsBgOver dialogsNameFgOver dialogsChatIconFgOver dialogsDateFgOver dialogsTextFgOver dialogsTextFgServiceOver
dialogsDraftFgOver dialogsVerifiedIconBgOver dialogsVerifiedIconFgOver dialogsSendingIconFgOver dialogsSentIconFgOver dialogsUnreadBgOver
dialogsUnreadBgMutedOver dialogsUnreadFgOver dialogsArchiveFgOver dialogsScamFgOver dialogsBgActive dialogsNameFgActive
dialogsChatIconFgActive dialogsDateFgActive dialogsTextFgActive dialogsTextFgServiceActive dialogsDraftFgActive dialogsVerifiedIconBgActive
dialogsVerifiedIconFgActive dialogsSendingIconFgActive dialogsSentIconFgActive dialogsUnreadBgActive dialogsUnreadBgMutedActive dialogsUnreadFgActive
dialogsOnlineBadgeFgActive dialogsScamFgActive dialogsRippleBg dialogsRippleBgActive searchedBarBg searchedBarFg
searchedTextMatchBg searchedTextMatchFg searchedTextCurrentMatchBg searchedTextCurrentMatchFg topBarBg emojiPanBg
emojiPanCategories emojiPanHeaderFg emojiPanHeaderBg emojiIconFg emojiSubIconFgActive stickerPanDeleteBg
stickerPanDeleteFg stickerPreviewBg stickerPanPremium1 stickerPanPremium2 historyTextInFg historyTextInFgSelected
historyTextOutFg historyTextOutFgSelected historyLinkInFg historyLinkInFgSelected historyLinkOutFg historyLinkOutFgSelected
historyFileNameInFg historyFileNameInFgSelected historyFileNameOutFg historyFileNameOutFgSelected historyOutIconFg historyOutIconFgSelected
historyIconFgInverted historySendingOutIconFg historySendingInIconFg historySendingInvertedIconFg historyCallArrowInFg historyCallArrowInFgSelected
historyCallArrowMissedInFg historyCallArrowMissedInFgSelected historyCallArrowOutFg historyCallArrowOutFgSelected historyUnreadBarBg historyUnreadBarBorder
historyUnreadBarFg historyForwardChooseBg historyForwardChooseFg historyPeer1NameFg historyPeer1NameFgSelected historyPeer1UserpicBg
historyPeer2NameFg historyPeer2NameFgSelected historyPeer2UserpicBg historyPeer3NameFg historyPeer3NameFgSelected historyPeer3UserpicBg
historyPeer4NameFg historyPeer4NameFgSelected historyPeer4UserpicBg historyPeer5NameFg historyPeer5NameFgSelected historyPeer5UserpicBg
historyPeer6NameFg historyPeer6NameFgSelected historyPeer6UserpicBg historyPeer7NameFg historyPeer7NameFgSelected historyPeer7UserpicBg
historyPeer8NameFg historyPeer8NameFgSelected historyPeer8UserpicBg historyPeerUserpicFg historyPeerSavedMessagesBg historyPeerArchiveUserpicBg
historyPeer1UserpicBg2 historyPeer2UserpicBg2 historyPeer3UserpicBg2 historyPeer4UserpicBg2 historyPeer5UserpicBg2 historyPeer6UserpicBg2
historyPeer7UserpicBg2 historyPeer8UserpicBg2 historyPeerSavedMessagesBg2 settingsIconBg1 settingsIconBg2 settingsIconBg3
settingsIconBg4 settingsIconBg5 settingsIconBg6 settingsIconBg8 settingsIconBgArchive settingsIconFg
historyScrollBarBg historyScrollBarBgOver historyScrollBg historyScrollBgOver msgInBg msgInBgSelected
msgOutBg msgOutBgSelected msgSelectOverlay msgStickerOverlay msgInServiceFg msgInServiceFgSelected
msgOutServiceFg msgOutServiceFgSelected msgInShadow msgInShadowSelected msgOutShadow msgOutShadowSelected
msgInDateFg msgInDateFgSelected msgOutDateFg msgOutDateFgSelected msgServiceFg msgServiceBg
msgServiceBgSelected msgInReplyBarColor msgInReplyBarSelColor msgOutReplyBarColor msgOutReplyBarSelColor msgImgReplyBarColor
msgInMonoFg msgOutMonoFg msgInMonoFgSelected msgOutMonoFgSelected msgDateImgFg msgDateImgBg
msgDateImgBgOver msgDateImgBgSelected msgFileThumbLinkInFg msgFileThumbLinkInFgSelected msgFileThumbLinkOutFg msgFileThumbLinkOutFgSelected
msgFileInBg msgFileInBgOver msgFileInBgSelected msgFileOutBg msgFileOutBgSelected msgFile1Bg
msgFile1BgDark msgFile1BgOver msgFile1BgSelected msgFile2Bg msgFile2BgDark msgFile2BgOver
msgFile2BgSelected msgFile3Bg msgFile3BgDark msgFile3BgOver msgFile3BgSelected msgFile4Bg
msgFile4BgDark msgFile4BgOver msgFile4BgSelected historyFileInIconFg historyFileInIconFgSelected historyFileInRadialFg
historyFileInRadialFgSelected historyFileOutIconFg historyFileOutIconFgSelected historyFileOutRadialFg historyFileOutRadialFgSelected historyFileThumbIconFg
historyFileThumbIconFgSelected historyFileThumbRadialFg historyFileThumbRadialFgSelected historyVideoMessageProgressFg msgWaveformInActive msgWaveformInActiveSelected
msgWaveformInInactive msgWaveformInInactiveSelected msgWaveformOutActive msgWaveformOutActiveSelected msgWaveformOutInactive msgWaveformOutInactiveSelected
msgBotKbOverBgAdd msgBotKbIconFg msgBotKbRippleBg mediaInFg mediaInFgSelected mediaOutFg
mediaOutFgSelected youtubePlayIconBg youtubePlayIconFg videoPlayIconBg videoPlayIconFg toastBg
toastFg historyToDownBg historyToDownBgOver historyToDownBgRipple historyToDownFg historyToDownFgOver
historyToDownShadow historyComposeAreaBg historyComposeAreaFg historyComposeAreaFgService historyComposeIconFg historyComposeIconFgOver
historySendIconFg historySendIconFgOver historyPinnedBg historyReplyBg historyReplyIconFg historyReplyCancelFg
historyReplyCancelFgOver historyComposeButtonBg historyComposeButtonBgOver historyComposeButtonBgRipple mapPointDrop mapPointDot
overviewCheckBg overviewCheckBgActive overviewCheckBorder overviewCheckFgActive overviewPhotoSelectOverlay profileStatusFgOver
profileVerifiedCheckBg profileVerifiedCheckFg profileAdminStartFg notificationsBoxMonitorFg notificationsBoxScreenBg notificationSampleUserpicFg
notificationSampleCloseFg notificationSampleTextFg notificationSampleNameFg mainMenuBg mainMenuCoverBg mainMenuCloudFg
mainMenuCloudBg mediaPlayerBg mediaPlayerActiveFg mediaPlayerInactiveFg mediaPlayerDisabledFg mediaviewFileBg
mediaviewFileNameFg mediaviewFileSizeFg mediaviewFileRedCornerFg mediaviewFileYellowCornerFg mediaviewFileGreenCornerFg mediaviewFileBlueCornerFg
mediaviewFileExtFg mediaviewMenuBg mediaviewMenuBgOver mediaviewMenuBgRipple mediaviewMenuFg mediaviewBg
mediaviewVideoBg mediaviewControlBg mediaviewControlFg mediaviewCaptionBg mediaviewCaptionFg mediaviewTextLinkFg
mediaviewSaveMsgBg mediaviewSaveMsgFg mediaviewPlaybackActive mediaviewPlaybackInactive mediaviewPlaybackActiveOver mediaviewPlaybackInactiveOver
mediaviewPlaybackProgressFg mediaviewPlaybackIconFg mediaviewPlaybackIconFgOver mediaviewPlaybackIconRipple mediaviewPipControlsFg mediaviewPipControlsFgOver
mediaviewPipPlaybackActive mediaviewPipPlaybackInactive mediaviewTransparentBg mediaviewTransparentFg notificationBg callBg
callBgOpaque callBgButton callNameFg callStatusFg callIconBg callIconFg
callIconBgActive callIconFgActive callIconActiveRipple callAnswerBg callAnswerRipple callAnswerBgOuter
callHangupBg callHangupRipple callMuteRipple groupCallBg groupCallActiveFg groupCallMembersBg
groupCallMembersBgOver groupCallMembersBgRipple groupCallMembersFg groupCallMemberActiveIcon groupCallMemberActiveStatus groupCallMemberInactiveIcon
groupCallMemberInactiveStatus groupCallMemberMutedIcon groupCallMemberNotJoinedStatus groupCallIconFg groupCallLive1 groupCallLive2
groupCallMuted1 groupCallMuted2 groupCallForceMutedBar1 groupCallForceMutedBar2 groupCallForceMutedBar3 groupCallForceMuted1
groupCallForceMuted2 groupCallForceMuted3 groupCallMenuBg groupCallMenuBgOver groupCallMenuBgRipple groupCallLeaveBg
groupCallLeaveBgRipple groupCallVideoTextFg groupCallVideoSubTextFg callBarBg callBarMuteRipple callBarBgMuted
callBarFg importantTooltipBg importantTooltipFg importantTooltipFgLink outdatedFg outdateSoonBg
outdatedBg spellUnderline walletTitleBg walletTitleBgActive walletTitleButtonBg walletTitleButtonFg
walletTitleButtonBgOver walletTitleButtonFgOver walletTitleButtonBgActive walletTitleButtonFgActive walletTitleButtonBgActiveOver walletTitleButtonFgActiveOver
walletTitleButtonCloseBg walletTitleButtonCloseFg walletTitleButtonCloseBgOver walletTitleButtonCloseFgOver walletTitleButtonCloseBgActive walletTitleButtonCloseFgActive
walletTitleButtonCloseBgActiveOver walletTitleButtonCloseFgActiveOver walletTopBg walletBalanceFg walletSubBalanceFg walletTopLabelFg
walletTopIconFg walletTopIconRipple sideBarBg sideBarBgActive sideBarBgRipple sideBarTextFg
sideBarTextFgActive sideBarIconFg sideBarIconFgActive sideBarBadgeBg sideBarBadgeBgActive sideBarBadgeBgMuted
sideBarBadgeBgMutedActive sideBarBadgeFg songCoverOverlayFg photoEditorItemBaseHandleFg premiumButtonBg1 premiumButtonBg2
premiumButtonBg3 premiumButtonFg premiumIconBg1 premiumIconBg2 premiumIconBg3 statisticsChartInactive
statisticsChartActive statisticsChartLineBlue statisticsChartLineGreen statisticsChartLineRed statisticsChartLineGolden statisticsChartLineLightblue
statisticsChartLineLightgreen statisticsChartLineOrange statisticsChartLineIndigo statisticsChartLinePurple statisticsChartLineCyan creditsBg1
creditsBg2 creditsBg3 creditsFg creditsStroke currencyFg rankAdminFg
rankOwnerFg rankUserFg dialogsMentionIconFg dialogsReactionIconFg dialogsPollIconFg
""".split()


def desktop(t):
    result = {}
    def group(names, colour):
        for key in names.split():
            result[key] = colour
    group('windowBg dialogsBg menuBg titleBg titleBgActive topBarBg historyComposeAreaBg', t['panel'])
    group('windowFg windowBoldFg dialogsNameFg historyTextInFg historyTextOutFg titleFg titleFgActive', t['fg'])
    group('windowBgOver windowBgRipple dialogsBgOver menuBgOver menuBgRipple filterInputInactiveBg', t['hover'])
    group('windowSubTextFg windowSubTextFgOver dialogsTextFg dialogsDateFg placeholderFg placeholderFgActive menuIconFg checkboxFg', t['muted'])
    group('windowBgActive windowActiveTextFg activeButtonBg activeButtonBgOver activeLineFg historyLinkInFg historyLinkOutFg dialogsUnreadBg', t['accent'])
    group('windowFgActive activeButtonFg dialogsUnreadFg', t['onaccent'])
    group('dialogsBgActive', t['accent'])
    group('dialogsNameFgActive dialogsTextFgActive dialogsDateFgActive dialogsTextFgServiceActive dialogsChatIconFgActive dialogsSentIconFgActive dialogsSendingIconFgActive dialogsDraftFgActive dialogsScamFgActive', t['onaccent'])
    group('dialogsUnreadBgActive', t['onaccent'])
    group('dialogsUnreadFgActive', t['accent'])
    group('dialogsUnreadBgMuted', t['muted'])
    group('msgInBg', t['incoming'])
    group('msgOutBg', t['outgoing'])
    group('msgInBgSelected msgOutBgSelected', t['hover'])
    group('msgInDateFg msgOutDateFg', t['muted'])
    group('historyComposeAreaFg historyComposeIconFgOver', t['fg'])
    group('historyComposeAreaFgService historyComposeIconFg', t['muted'])
    group('inputBorderFg scrollBg scrollBgOver', t['hover'])
    group('scrollBarBg scrollBarBgOver', t['muted'])
    group('attentionButtonFg attentionButtonFgOver activeLineFgError dialogsDraftFg', t['red'])
    group('windowShadowFg shadowFg', '#00000040')
    group('msgServiceBg', t['panel'])
    group('msgServiceFg', t['fg'])
    group('historyPeerUserpicFg', '#fbf6e9')
    for n, colour in enumerate(('#d21f2a', '#1f8a4c', '#b07c0a', '#197c86', '#805b96', '#ab476b', '#26756b', '#a8592e'), 1):
        group(f'historyPeer{n}UserpicBg historyPeer{n}UserpicBg2', colour)
        group(f'historyPeer{n}NameFg', t['accent'] if n % 2 else t['gold'])
    unknown = set(result) - set(DESKTOP_KEYS)
    if unknown:
        raise ValueError(f'Unknown Desktop keys: {unknown}')
    for key in DESKTOP_KEYS:
        if key in result:
            continue
        low = key.lower()
        if 'shadow' in low or 'overlay' in low or 'fade' in low:
            ref = 'shadowFg'
        elif 'error' in low or 'danger' in low or 'missed' in low or 'scam' in low:
            ref = 'attentionButtonFg'
        elif 'out' in low and ('date' in low or 'icon' in low):
            ref = 'msgOutDateFg'
        elif 'bg' in low:
            ref = 'windowBgOver' if any(s in low for s in ('over', 'selected', 'ripple')) else 'windowBg'
        elif any(s in low for s in ('link', 'active', 'online', 'service', 'progress', 'checked')):
            ref = 'windowActiveTextFg'
        elif any(s in low for s in ('subtext', 'placeholder', 'date', 'icon', 'disabled', 'border')):
            ref = 'windowSubTextFg'
        else:
            ref = 'windowFg'
        result[key] = ref
    return result


def android(t):
    result = {}
    def group(names, colour):
        argb = int('ff' + colour[1:], 16) - (1 << 32)
        for key in names.split():
            result[key] = argb
    group('actionBarDefault actionBarDefaultArchived windowBackgroundWhite chat_messagePanelBackground chats_menuBackground', t['panel'])
    group('actionBarDefaultIcon actionBarDefaultTitle actionBarDefaultSearch windowBackgroundWhiteBlackText chats_name chats_nameArchived chat_messagePanelText chats_menuItemText', t['fg'])
    group('actionBarDefaultSubtitle actionBarDefaultSearchPlaceholder chats_message chats_date windowBackgroundWhiteGrayText windowBackgroundWhiteGrayText2 chat_messagePanelHint chat_messagePanelIcons chat_inTimeText chat_outTimeText', t['muted'])
    group('windowBackgroundGray listSelectorSDK21 actionBarDefaultSelector chat_inBubbleSelected chat_outBubbleSelected divider', t['hover'])
    group('windowBackgroundWhiteBlueText windowBackgroundWhiteLinkText chat_messagePanelCursor chat_messageLinkIn chat_messageLinkOut chat_messagePanelSend chats_actionBackground chats_unreadCounter switchTrackChecked checkbox radioBackgroundChecked', t['accent'])
    group('chats_unreadCounterText chats_actionIcon checkboxCheck switchTrackBlueThumbChecked', t['onaccent'])
    group('chats_unreadCounterMuted switchTrack radioBackground', t['muted'])
    group('switchTrackBlueThumb', t['panel'])
    group('chat_inBubble', t['incoming'])
    group('chat_outBubble', t['outgoing'])
    group('chat_messageTextIn chat_messageTextOut', t['fg'])
    group('chat_outSentCheck chat_outSentCheckSelected chat_outSentCheckRead chat_outSentCheckReadSelected', t['accent'])
    group('chat_serviceBackground', t['panel'])
    group('chat_serviceText', t['fg'])
    group('avatar_text', '#fbf6e9')
    for name, colour in zip(('Red', 'Orange', 'Violet', 'Green', 'Cyan', 'Blue', 'Pink'),
                            ('#d21f2a', '#b07c0a', '#805b96', '#1f8a4c', '#197c86', '#356f98', '#ab476b')):
        group('avatar_background' + name, colour)
    # A nonzero chat_wallpaper takes precedence over WPS in Theme.java.
    # Zero deliberately enables the embedded image instead of hiding it.
    result['chat_wallpaper'] = 0
    return result


def tile(t):
    path = OUT / 'backgrounds/tatar-doodles-pattern.png'
    if not path.is_file():
        raise SystemExit(f'Missing {path}; run python3 build.py backgrounds first.')
    with Image.open(path) as source:
        mask = source.convert('RGBA').getchannel('A')
        if mask.getextrema() == (255, 255):
            raise ValueError('Pattern must have transparent background')
        return Image.composite(Image.new('RGB', source.size, t['pattern']),
                               Image.new('RGB', source.size, t['bg']), mask)


def preview(t, pattern):
    im = Image.new('RGB', (660, 900), t['bg'])
    small = pattern.resize((460, 460), Image.Resampling.LANCZOS)
    for y in range(0, 900, 460):
        for x in range(0, 660, 460):
            im.paste(small, (x, y))
    d = ImageDraw.Draw(im)
    def text(x, y, s, size=22, colour=None):
        font = ImageFont.truetype(str(ROOT / 'fonts/ptsans/PT_Sans-Web-Regular.ttf'), size)
        d.text((x, y), s, font=font, fill=colour or t['fg'])
    d.rectangle((0, 0, 660, 116), fill=t['panel'])
    text(28, 16, t['name'], 34)
    text(28, 67, 'Әби • online', 22, t['accent'])
    d.ellipse((581, 31, 623, 73), fill=t['accent'])
    text(594, 36, '3', 23, t['onaccent'])
    d.rounded_rectangle((229, 144, 431, 184), 18, fill=t['panel'])
    text(251, 151, '1 January 2027', 20)
    for box, outgoing, lines, time in [((25, 221, 488, 347), False, ['Яңа ел белән!', 'Чәй эчтеңме?'], '00:01'),
                                      ((137, 390, 635, 516), True, ['Әйе! Чәй вакыты.', 'The kettle is ready.'], '00:02'),
                                      ((25, 563, 510, 709), False, ['Кузакларың сау булсын!', 'May your pods stay healthy.'], '00:03')]:
        d.rounded_rectangle(box, 22, fill=t['outgoing'] if outgoing else t['incoming'])
        x,y,_,_ = box
        d.rounded_rectangle((x+6, y+17, x+10, y+69), 2, fill=t['gold'] if outgoing else t['red'])
        for i, line in enumerate(lines):
            text(x+20, y+17+36*i, line, 24)
        text(box[2]-80, box[3]-29, time, 17, t['muted'])
    d.rectangle((0, 798, 660, 900), fill=t['panel'])
    d.rounded_rectangle((19, 818, 556, 879), 25, fill=t['hover'])
    text(41, 833, 'Message…', 23, t['muted'])
    d.ellipse((576, 820, 637, 881), fill=t['accent'])
    d.polygon(((591, 837), (624, 850), (591, 864), (599, 851)), fill=t['onaccent'])
    return im


DESKTOP_REQUIRED = set('windowBg windowFg dialogsBg dialogsBgActive msgInBg msgOutBg historyTextInFg historyTextOutFg historyLinkInFg historyLinkOutFg activeButtonBg titleBg historyComposeAreaBg scrollBarBg menuBg dialogsUnreadBg'.split())
ANDROID_REQUIRED = set('actionBarDefault chats_name chat_inBubble chat_outBubble chat_messageTextIn chat_messageTextOut chat_wallpaper windowBackgroundWhite switchTrackChecked checkbox avatar_backgroundRed chats_unreadCounter'.split())


def validate(desktop_path, android_path):
    with zipfile.ZipFile(desktop_path) as z:
        assert z.testzip() is None
        assert set(z.namelist()) == {'colors.tdesktop-theme', 'tiled.png'}
        resolved = {}
        for line in z.read('colors.tdesktop-theme').decode().splitlines():
            m = re.fullmatch(r'(\w+):\s*(#[0-9a-fA-F]{6}(?:[0-9a-fA-F]{2})?|\w+);', line)
            assert m, line
            k, v = m.groups()
            assert k not in resolved, k
            assert v.startswith('#') or v in resolved, (k, v)
            resolved[k] = v if v.startswith('#') else resolved[v]
        assert DESKTOP_REQUIRED <= resolved.keys()
        assert set(DESKTOP_KEYS) == resolved.keys()
        with Image.open(io.BytesIO(z.read('tiled.png'))) as im:
            im.verify()
    data = android_path.read_bytes()
    header, image = data.split(b'WPS\n', 1)
    assert image.endswith(b'\nWPE\n')
    with Image.open(io.BytesIO(image[:-5])) as im:
        im.verify()
    values = {}
    for line in header.decode().splitlines():
        k, v = line.split('=')
        assert k not in values
        values[k] = int(v)
        assert -(1 << 31) <= values[k] < (1 << 31)
    assert ANDROID_REQUIRED <= values.keys()
    assert values['chat_wallpaper'] == 0
    return len(resolved), len(values)


def main():
    dest = OUT / 'themes'
    dest.mkdir(parents=True, exist_ok=True)
    previews = []
    for slug, t in THEMES.items():
        pattern = tile(t)
        png = io.BytesIO()
        pattern.save(png, format='PNG')
        dp = dest / (slug + '.tdesktop-theme')
        with zipfile.ZipFile(dp, 'w', zipfile.ZIP_STORED) as z:
            z.writestr('colors.tdesktop-theme', ''.join(f'{k}: {v};\n' for k, v in desktop(t).items()))
            z.writestr('tiled.png', png.getvalue())
        # Android renders WPS as an image, not a repeating tile. Bake repetitions
        # into a portrait canvas; keep the same visual scale as the preview.
        wallpaper = Image.new('RGB', (1290, 2796))
        small = pattern.resize((920, 920), Image.Resampling.LANCZOS)
        for y in range(0, 2796, 920):
            for x in range(0, 1290, 920):
                wallpaper.paste(small, (x, y))
        jpg = io.BytesIO()
        wallpaper.save(jpg, format='JPEG', quality=92)
        ap = dest / (slug + '.attheme')
        ap.write_bytes(''.join(f'{k}={v}\n' for k,v in android(t).items()).encode() + b'WPS\n' + jpg.getvalue() + b'\nWPE\n')
        p = preview(t, pattern)
        p.save(dest / f'preview-{slug}.png')
        previews.append(p)
        nd, na = validate(dp, ap)
        print(f'{t["name"]} ({slug}): {nd} Desktop keys, {na} Android keys; ZIP, references, colours, WPS image OK')
    sheet = Image.new('RGB', (660 * 3, 900))
    for n, p in enumerate(previews):
        sheet.paste(p, (660*n, 0))
    sheet.save(OUT / 'preview-themes.png')
    for p in [*dest.glob('preview-*.png'), OUT / 'preview-themes.png']:
        with Image.open(p) as im:
            im.verify()
    print('Validated 6 themes and 4 PNG previews.')


if __name__ == '__main__':
    main()
