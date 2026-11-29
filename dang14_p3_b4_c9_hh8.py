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


def bt_dang14_p3_b4_c9_hh8(self):
    # Dạng 14: Tính diện tích tam giác vuông lớn từ diện tích tam giác vuông nhỏ đồng dạng
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        k_s = random.choice([1, 2, 3])
        ab = 20 * k_s
        bm = 10 * k_s
        mn = 6 * k_s
        bn = 8 * k_s
        s_bmn = 24 * (k_s**2)
        s_abc = 150 * (k_s**2)
        kq_str = str(s_abc)
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0,0);\n"
            "\\coordinate (B) at (0,3);\n"
            "\\coordinate (C) at (4,0);\n"
            "\\coordinate (M) at (0,1.5);\n"
            "\\coordinate (N) at ($(B)!(M)!(C)$);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(N);\n"
            "\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n"
            "\\fill (A) circle (1pt) node[below left] {$A$};\n"
            "\\fill (B) circle (1pt) node[above left] {$B$};\n"
            "\\fill (C) circle (1pt) node[below right] {$C$};\n"
            "\\fill (M) circle (1pt) node[left] {$M$};\n"
            "\\fill (N) circle (1pt) node[above right] {$N$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}\n"
        )

        # Nội dung câu hỏi
        noidungcauhoi = ('''Cho tam giác $ABC$ vuông tại $A$ có $AB = %s\\text{ cm}$. Gọi $M$ là trung điểm của $AB$. Kẻ $MN \\perp BC$ tại $N$. Biết diện tích tam giác $BMN$ bằng $%s\\text{ cm}^2$ và $BN > MN$. Tính diện tích tam giác $ABC$ (đơn vị: $\\text{cm}^2$).%s'''
                         % (ab, s_bmn, hinh_ve))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        # Nội dung lời giải
        loigiai = ('''Vì $M$ là trung điểm của $AB$ nên $BM = \\dfrac{AB}{2} = %s\\text{ cm}$.\\\\
Trong tam giác $BMN$ vuông tại $N$, ta có $MN^2 + BN^2 = BM^2 = %s^2 = %s$ và $\\dfrac{1}{2} MN \\cdot BN = %s \\Rightarrow MN \\cdot BN = %s$.\\\\
Suy ra $(BN + MN)^2 = BN^2 + MN^2 + 2 BN \\cdot MN = %s + %s = %s \\Rightarrow BN + MN = %s$.\\\\
Tương tự, $(BN - MN)^2 = %s - %s = %s$, mà $BN > MN$ nên $BN - MN = %s$.\\\\
Giải ra ta được $BN = %s\\text{ cm}$ và $MN = %s\\text{ cm}$.\\\\
Xét hai tam giác vuông $\\triangle BMN$ (vuông tại $N$) và $\\triangle BCA$ (vuông tại $A$) có góc nhọn $\\widehat{B}$ chung.\\\\
Suy ra $\\triangle BMN \\backsim \\triangle BCA$ theo tỉ số đồng dạng $k = \\dfrac{BN}{AB} = \\dfrac{%s}{%s} = 0,4$.\\\\
Vậy diện tích tam giác $ABC$ là $S_{ABC} = \\dfrac{S_{BMN}}{k^2} = \\dfrac{%s}{0,4^2} = %s\\text{ cm}^2$.'''
                   % (bm, bm, bm**2, s_bmn, 2*s_bmn, bm**2, 4*s_bmn, (bn+mn)**2, bn+mn, bm**2, 4*s_bmn, (bn-mn)**2, bn-mn, bn, mn, bn, ab, s_bmn, kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
