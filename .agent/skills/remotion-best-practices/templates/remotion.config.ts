import { Config } from '@remotion/cli/config';

/**
 * Remotion 配置模板
 * 包含常用的性能和渲染优化设置
 */

// 视频编码配置
Config.setVideoImageFormat('jpeg');
Config.setPixelFormat('yuv420p');
Config.setCodec('h264');

// 渲染质量 (0-51, 越小质量越高)
Config.setCrf(18);

// 并发渲染
Config.setConcurrency(4);

// 输出目录
Config.setOutputLocation('out');

// 启用浏览器日志
Config.setLog('verbose');

// Webpack 配置自定义
Config.overrideWebpackConfig((currentConfiguration) => {
    return {
        ...currentConfiguration,
        module: {
            ...currentConfiguration.module,
            rules: [
                ...(currentConfiguration.module?.rules || []),
                // 支持字体文件
                {
                    test: /\.(woff|woff2|ttf|otf|eot)$/,
                    type: 'asset/resource',
                },
                // 支持 CSV
                {
                    test: /\.csv$/,
                    loader: 'csv-loader',
                    options: {
                        dynamicTyping: true,
                        header: true,
                        skipEmptyLines: true,
                    },
                },
            ],
        },
    };
});

// 开发服务器配置
Config.setPort(3000);
Config.setPublicDir('./public');

// Lambda 渲染配置（可选）
// Config.setRegion('us-east-1');
// Config.setFunctionName('remotion-render-function');
