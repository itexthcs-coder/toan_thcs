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
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def bt_dang10_p3_b4_c9_hh8(self):
    # Dạng 10: Đường phân giác trong tam giác vuông kết hợp tam giác đồng dạng tính diện tích
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        k_scale = random.choice([1, 2, 3, 4])
        ad = 3 * k_scale
        dc = 5 * k_scale
        ab = 6 * k_scale
        ac = 8 * k_scale
        bc = 10 * k_scale
        s_dec = 6 * (k_scale**2)
        kq_str = str(s_dec)
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0,0);\n"
            "\\coordinate (B) at (0,3);\n"
            "\\coordinate (C) at (4,0);\n"
            "\\coordinate (D) at (1.5,0);\n"
            "\\coordinate (E) at ($(B)!(D)!(C)$);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D) (D)--(E);\n"
            "\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n"
            "\\fill (A) circle (1pt) node[below left] {$A$};\n"
            "\\fill (B) circle (1pt) node[above left] {$B$};\n"
            "\\fill (C) circle (1pt) node[below right] {$C$};\n"
            "\\fill (D) circle (1pt) node[below] {$D$};\n"
            "\\fill (E) circle (1pt) node[above right] {$E$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}\n"
        )

        # Nội dung câu hỏi
        noidungcauhoi = ('''Cho tam giác $ABC$ vuông tại $A$, đường phân giác trong $BD$ ($D \\in AC$). Biết $AD = %s\\text{ cm}$, $DC = %s\\text{ cm}$. Kẻ $DE \\perp BC$ tại $E$. Tính diện tích tam giác $DEC$ (đơn vị: $\\text{cm}^2$).%s'''
                         % (ad, dc, hinh_ve))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        # Nội dung lời giải
        loigiai = ('''Ta có $AC = AD + DC = %s + %s = %s\\text{ cm}$.\\\\
Vì $BD$ là đường phân giác của tam giác $ABC$ nên $\\dfrac{AB}{BC} = \\dfrac{AD}{DC} = \\dfrac{%s}{%s} = \\dfrac{3}{5}$.\\\\
Đặt $AB = 3x$ và $BC = 5x$ ($x > 0$). Áp dụng định lí Pythagore cho tam giác $ABC$ vuông tại $A$, ta có:\\\\
$AC^2 = BC^2 - AB^2 = (5x)^2 - (3x)^2 = 16x^2$, suy ra $AC = 4x$.\\\\
Mà $AC = %s\\text{ cm}$ nên $4x = %s \\Rightarrow x = %s\\text{ cm}$. Do đó $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$.\\\\
Xét hai tam giác vuông $\\triangle DEC$ (vuông tại $E$) và $\\triangle ABC$ (vuông tại $A$) có góc nhọn $\\widehat{C}$ chung.\\\\
Suy ra $\\triangle DEC \\backsim \\triangle ABC$ theo tỉ số đồng dạng $k = \\dfrac{DC}{BC} = \\dfrac{%s}{%s} = \\dfrac{1}{2}$.\\\\
Vậy diện tích tam giác $DEC$ là:\\\\
$S_{DEC} = k^2 \\cdot S_{ABC} = \\left(\\dfrac{1}{2}\\right)^2 \\cdot \\left(\\dfrac{1}{2} \\cdot %s \\cdot %s\\right) = %s\\text{ cm}^2$.'''
                   % (ad, dc, ac, ad, dc, ac, ac, 2*k_scale, ab, bc, dc, bc, ab, ac, kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
