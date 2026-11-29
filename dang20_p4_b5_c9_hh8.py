import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D


def bt_dang20_p4_b5_c9_hh8(self):
    # Dạng 20: Bản vẽ thu nhỏ trong thiết kế cảnh quan (Thực tế)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k_m = random.choice([1, 2])
        ab_m = 20 * k_m
        cd_m = 35 * k_m
        ad_m = 20 * k_m
        bc_m = 25 * k_m
        p_real_m = ab_m + cd_m + ad_m + bc_m
        s_real_m2 = ((ab_m + cd_m) * ad_m) // 2

        scale_den = 500
        p_map_cm = p_real_m // 5
        s_map_cm2 = s_real_m2 // 25

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (C) at (4.2,0);\n'
            '\\coordinate (A) at (0,2.4);\n'
            '\\coordinate (B) at (2.4,2.4);\n'
            '\\coordinate (H) at (2.4,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt, dashed] (B)--(H);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Một khu đất công viên hình thang vuông $ABCD$ ($\\widehat{A} = \\widehat{D} = 90^\\circ$) có đáy nhỏ $AB = %s\\text{ m}$, '
            'đáy lớn $CD = %s\\text{ m}$ và chiều cao $AD = %s\\text{ m}$. Kiến trúc sư vẽ lại khu đất này trên bản đồ quy hoạch '
            'sao cho hình trên bản vẽ đồng dạng với khu đất thực tế với tỉ số đồng dạng $k = \\frac{1}{%s}$.\\\n'
            'a) Tính chu vi của khu đất công viên trên bản vẽ (theo đơn vị $\\text{cm}$).\\\n'
            'b) Tính diện tích của khu đất công viên trên bản vẽ (theo đơn vị $\\text{cm}^2$).\n%s'
            % (ab_m, cd_m, ad_m, scale_den, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Kẻ $BH \\perp CD$ tại $H$. Tứ giác $ABHD$ là hình chữ nhật nên $DH = AB = %s\\text{ m}$, $BH = AD = %s\\text{ m}$.\\\n'
            'Suy ra $HC = CD - DH = %s - %s = %s\\text{ m}$.\\\n'
            'Áp dụng định lí Pythagore cho $\\Delta BHC$ vuông tại $H$: $BC = \\sqrt{BH^2 + HC^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ m}$.\\\n'
            'Chu vi khu đất thực tế là: $C_{\\text{thực}} = %s + %s + %s + %s = %s\\text{ m} = %s\\text{ cm}$.\\\n'
            'Vì hình trên bản vẽ đồng dạng với khu đất thực tế theo tỉ số $k = \\frac{1}{%s}$ nên chu vi trên bản vẽ là:\\\n'
            '$C_{\\text{bản vẽ}} = %s \\cdot \\frac{1}{%s} = %s\\text{ cm}$.\n'
            '\\item Diện tích khu đất thực tế là: $S_{\\text{thực}} = \\frac{(%s + %s) \\cdot %s}{2} = %s\\text{ m}^2 = %s\\text{ cm}^2$.\\\n'
            'Tỉ số diện tích bằng bình phương tỉ số đồng dạng, nên diện tích khu đất trên bản vẽ là:\\\n'
            '$S_{\\text{bản vẽ}} = %s \\cdot \\left(\\frac{1}{%s}\\right)^2 = \\frac{%s}{%s} = %s\\text{ cm}^2$.\n'
            '\\end{enumEX}'
            % (
                ab_m, ad_m, cd_m, ab_m, cd_m - ab_m,
                ad_m, cd_m - ab_m, bc_m,
                ab_m, bc_m, cd_m, ad_m, p_real_m, p_real_m * 100,
                scale_den, p_real_m * 100, scale_den, p_map_cm,
                ab_m, cd_m, ad_m, s_real_m2, s_real_m2 * 10000,
                s_real_m2 * 10000, scale_den, s_real_m2 * 10000, scale_den * scale_den, s_map_cm2
            )
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n' +
        '\\loigiai{\n' + str(loigiai) + '}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
