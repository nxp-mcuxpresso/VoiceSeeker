
if(CONFIG_MCUX_PRJSEG_middleware.audio_voice.components.voice_seeker)

endif()
if(CONFIG_MCUX_COMPONENT_middleware.audio_voice.components.voice_seeker.cm4)
    mcux_add_source(
        SOURCES *.txt
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM4/
    )
    mcux_add_source(
        SOURCES include/*.h
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM4/
    )
    mcux_add_library(
        LIBS lib/libvoiceseeker_no_aec.a
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM4/
    )
    mcux_add_include(
        TOOLCHAINS armgcc mcux
        INCLUDES include
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM4/
    )
endif()

if(CONFIG_MCUX_COMPONENT_middleware.audio_voice.components.voice_seeker.cm7)
    mcux_add_source(
        SOURCES *.txt
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM7/
    )
    mcux_add_source(
        SOURCES include/*.h
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM7/
    )
    mcux_add_library(
        LIBS lib/libvoiceseeker_no_aec.a
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM7/
    )
    mcux_add_include(
        TOOLCHAINS armgcc mcux
        INCLUDES include
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM7/
    )
endif()

if(CONFIG_MCUX_COMPONENT_middleware.audio_voice.components.voice_seeker.cm7_iMX95)
    mcux_add_source(
        SOURCES *.txt
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/i.MX95_CortexM7/
    )
    mcux_add_source(
        SOURCES include/*.h
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/i.MX95_CortexM7/
    )
    mcux_add_library(
        LIBS lib/libvoiceseeker_no_aec.a
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/i.MX95_CortexM7/
    )
    mcux_add_include(
        TOOLCHAINS armgcc mcux
        INCLUDES include
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/i.MX95_CortexM7/
    )
endif()

if(CONFIG_MCUX_COMPONENT_middleware.audio_voice.components.voice_seeker.cm33)
    mcux_add_source(
        SOURCES *.txt
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33/
    )
    mcux_add_source(
        SOURCES include/*.h
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33/
    )
    mcux_add_library(
        LIBS lib/libvoiceseeker_no_aec.a
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33/
    )
    mcux_add_include(
        TOOLCHAINS armgcc mcux
        INCLUDES include
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33/
    )
endif()

if(CONFIG_MCUX_COMPONENT_middleware.audio_voice.components.voice_seeker.cm33_nodsp)
    mcux_add_source(
        SOURCES *.txt
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33_noDSP/
    )
    mcux_add_source(
        SOURCES include/*.h
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33_noDSP/
    )
    mcux_add_library(
        LIBS lib/libvoiceseeker_no_aec.a
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33_noDSP/
    )
    mcux_add_include(
        TOOLCHAINS armgcc mcux
        INCLUDES include
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33_noDSP/
    )
endif()

if(CONFIG_MCUX_COMPONENT_middleware.audio_voice.components.voice_seeker.hifi4)
    mcux_add_source(
        SOURCES *.txt
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT685_HiFi4/
    )
    mcux_add_source(
        SOURCES include/*.h
        TOOLCHAINS xcc xtensa
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT685_HiFi4/
    )
    mcux_add_library(
        LIBS lib/libvoiceseeker_no_aec.a
        TOOLCHAINS xcc xtensa
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT685_HiFi4/
    )
    mcux_add_include(
        TOOLCHAINS xcc xtensa
        INCLUDES include
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT685_HiFi4/
    )
    mcux_add_macro(
        CC "-DHIFI4=1"
    )
endif()

if(CONFIG_MCUX_COMPONENT_middleware.audio_voice.components.voice_seeker.fusionf1)
    mcux_add_source(
        SOURCES *.txt
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT595_FusionF1/
    )
    mcux_add_source(
        SOURCES include/*.h
        TOOLCHAINS xcc xtensa
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT595_FusionF1/
    )
    mcux_add_library(
        LIBS lib/libvoiceseeker_no_aec.a
        TOOLCHAINS xcc xtensa
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT595_FusionF1/
    )
    mcux_add_include(
        TOOLCHAINS xcc xtensa
        INCLUDES include
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT595_FusionF1/
    )
    mcux_add_macro(
        CC "-DFUSIONDSP=1"
    )
endif()

if(CONFIG_MCUX_COMPONENT_middleware.audio_voice.components.voice_seeker.rdsp_utilities_public.cm4)
    mcux_add_source(
        SOURCES include/*.h
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM4/rdsp_utilities_public/
    )
    mcux_add_source(
        SOURCES rdsp_memory_utils_public/*.h
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM4/rdsp_utilities_public/
    )
    mcux_add_source(
        SOURCES rdsp_memory_utils_public/*.c
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM4/rdsp_utilities_public/
    )
    mcux_add_include(
        TOOLCHAINS armgcc mcux
        INCLUDES include
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM4/rdsp_utilities_public/
    )
    mcux_add_include(
        TOOLCHAINS armgcc mcux
        INCLUDES rdsp_memory_utils_public
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM4/rdsp_utilities_public/
    )
endif()

if(CONFIG_MCUX_COMPONENT_middleware.audio_voice.components.voice_seeker.rdsp_utilities_public.cm7)
    mcux_add_source(
        SOURCES include/*.h
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM7/rdsp_utilities_public/
    )
    mcux_add_source(
        SOURCES rdsp_memory_utils_public/*.h
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM7/rdsp_utilities_public/
    )
    mcux_add_source(
        SOURCES rdsp_memory_utils_public/*.c
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM7/rdsp_utilities_public/
    )
    mcux_add_include(
        TOOLCHAINS armgcc mcux
        INCLUDES include
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM7/rdsp_utilities_public/
    )
    mcux_add_include(
        TOOLCHAINS armgcc mcux
        INCLUDES rdsp_memory_utils_public
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM7/rdsp_utilities_public/
    )
endif()

if(CONFIG_MCUX_COMPONENT_middleware.audio_voice.components.voice_seeker.rdsp_utilities_public.cm7_iMX95)
    mcux_add_source(
        SOURCES include/*.h
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/i.MX95_CortexM7/rdsp_utilities_public/
    )
    mcux_add_source(
        SOURCES rdsp_memory_utils_public/*.h
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/i.MX95_CortexM7/rdsp_utilities_public/
    )
    mcux_add_source(
        SOURCES rdsp_memory_utils_public/*.c
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/i.MX95_CortexM7/rdsp_utilities_public/
    )
    mcux_add_include(
        TOOLCHAINS armgcc mcux
        INCLUDES include
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/i.MX95_CortexM7/rdsp_utilities_public/
    )
    mcux_add_include(
        TOOLCHAINS armgcc mcux
        INCLUDES rdsp_memory_utils_public
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/i.MX95_CortexM7/rdsp_utilities_public/
    )
endif()

if(CONFIG_MCUX_COMPONENT_middleware.audio_voice.components.voice_seeker.rdsp_utilities_public.cm33)
    mcux_add_source(
        SOURCES include/*.h
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33/rdsp_utilities_public/
    )
    mcux_add_source(
        SOURCES rdsp_memory_utils_public/*.h
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33/rdsp_utilities_public/
    )
    mcux_add_source(
        SOURCES rdsp_memory_utils_public/*.c
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33/rdsp_utilities_public/
    )
    mcux_add_include(
        TOOLCHAINS armgcc mcux
        INCLUDES include
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33/rdsp_utilities_public/
    )
    mcux_add_include(
        TOOLCHAINS armgcc mcux
        INCLUDES rdsp_memory_utils_public
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33/rdsp_utilities_public/
    )
endif()

if(CONFIG_MCUX_COMPONENT_middleware.audio_voice.components.voice_seeker.rdsp_utilities_public.cm33_noDSP)
    mcux_add_source(
        SOURCES include/*.h
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33_noDSP/rdsp_utilities_public/
    )
    mcux_add_source(
        SOURCES rdsp_memory_utils_public/*.h
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33_noDSP/rdsp_utilities_public/
    )
    mcux_add_source(
        SOURCES rdsp_memory_utils_public/*.c
        TOOLCHAINS armgcc mcux
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33_noDSP/rdsp_utilities_public/
    )
    mcux_add_include(
        TOOLCHAINS armgcc mcux
        INCLUDES include
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33_noDSP/rdsp_utilities_public/
    )
    mcux_add_include(
        TOOLCHAINS armgcc mcux
        INCLUDES rdsp_memory_utils_public
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/ARM_CortexM33_noDSP/rdsp_utilities_public/
    )
endif()

if(CONFIG_MCUX_COMPONENT_middleware.audio_voice.components.voice_seeker.rdsp_utilities_public.hifi4)
    mcux_add_source(
        SOURCES include/*.h
        TOOLCHAINS xcc xtensa
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT685_HiFi4/rdsp_utilities_public/
    )
    mcux_add_source(
        SOURCES rdsp_memory_utils_public/*.h
        TOOLCHAINS xcc xtensa
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT685_HiFi4/rdsp_utilities_public/
    )
    mcux_add_source(
        SOURCES rdsp_memory_utils_public/*.c
        TOOLCHAINS xcc xtensa
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT685_HiFi4/rdsp_utilities_public/
    )
    mcux_add_include(
        TOOLCHAINS xcc xtensa
        INCLUDES include
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT685_HiFi4/rdsp_utilities_public/
    )
    mcux_add_include(
        TOOLCHAINS xcc xtensa
        INCLUDES rdsp_memory_utils_public
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT685_HiFi4/rdsp_utilities_public/
    )
endif()

if(CONFIG_MCUX_COMPONENT_middleware.audio_voice.components.voice_seeker.rdsp_utilities_public.fusionf1)
    mcux_add_source(
        SOURCES include/*.h
        TOOLCHAINS xcc xtensa
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT595_FusionF1/rdsp_utilities_public/
    )
    mcux_add_source(
        SOURCES rdsp_memory_utils_public/*.h
        TOOLCHAINS xcc xtensa
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT595_FusionF1/rdsp_utilities_public/
    )
    mcux_add_source(
        SOURCES rdsp_memory_utils_public/*.c
        TOOLCHAINS xcc xtensa
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT595_FusionF1/rdsp_utilities_public/
    )
    mcux_add_include(
        TOOLCHAINS xcc xtensa
        INCLUDES include
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT595_FusionF1/rdsp_utilities_public/
    )
    mcux_add_include(
        TOOLCHAINS xcc xtensa
        INCLUDES rdsp_memory_utils_public
        BASE_PATH ${SdkRootDirPath}/middleware/audio_voice/components/voice_seeker/RT595_FusionF1/rdsp_utilities_public/
    )
endif()
