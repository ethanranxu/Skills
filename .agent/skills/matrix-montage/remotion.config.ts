import { Config } from '@remotion/cli/config';

// 视频编码配置
Config.setVideoImageFormat('jpeg');
Config.setPixelFormat('yuv420p');
Config.setCodec('h264');

// 高质量渲染
Config.setCrf(18);

// 并发渲染
Config.setConcurrency(4);

// 输出配置
Config.setOutputLocation('out');
