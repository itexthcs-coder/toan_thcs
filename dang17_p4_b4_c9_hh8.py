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

def fmt_vn(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.denominator in (2, 4, 5, 8, 10, 16, 20, 25, 40, 50, 100):
            s = f"{float(val):g}".replace('.', ',')
            return s
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    if isinstance(val, (float, Decimal)):
        s = f"{val:g}".replace('.', ',')
        return s
    return str(val)

def bt_dang17_p4_b4_c9_hh8(self):
    # Dạng 17: Ứng dụng thực tế - Thiết kế cầu thang thoát hiểm và chiếu nghỉ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_so = [(1.5, 2.0, 2.5), (1.8, 2.4, 3.0), (2.1, 2.8, 3.5)]
        h1, d1, l1 = random.choice(bo_so)
        h_tong = round(2 * h1, 1)
        l_tong = round(2 * l1, 1)

        s_h1 = fmt_vn(h1)
        s_d1 = fmt_vn(d1)
        s_l1 = fmt_vn(l1)
        s_htong = fmt_vn(h_tong)
        s_ltong = fmt_vn(l_tong)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (H) at (2.4,0);\n'
            '\\coordinate (B) at (2.4,1.6);\n'
            '\\coordinate (C) at (3.4,1.6);\n'
            '\\coordinate (K) at (5.8,1.6);\n'
            '\\coordinate (D) at (5.8,3.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D) (A)--(H)--(B) (C)--(K)--(D);\n'
            '\\draw (H) rectangle ($(H)+(-0.2,0.2)$);\n'
            '\\draw (K) rectangle ($(K)+(-0.2,0.2)$);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (H) circle (1pt) node[below right] {$H$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (K) circle (1pt) node[below right] {$K$};\n'
            '\\fill (D) circle (1pt) node[above] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Một tòa nhà thiết kế cầu thang bộ nối từ tầng $1$ lên tầng $2$ có chiều cao tổng cộng là $%s\\text{ m}$. Cầu thang gồm hai nhịp thẳng có cùng độ dốc (góc nghiêng so với mặt sàn bằng nhau) ngăn cách bởi một chiếu nghỉ nằm ngang ở độ cao $%s\\text{ m}$ so với sàn tầng $1$. Biết chiều dài mặt nghiêng của nhịp cầu thang thứ nhất là $%s\\text{ m}$ và khoảng cách theo phương ngang của nhịp thứ hai là $%s\\text{ m}$.\\\\
a) Chứng minh hai tam giác vuông mô phỏng mặt cắt của hai nhịp cầu thang đồng dạng với nhau.\\\\
b) Tính tổng chiều dài phần tay vịn lắp dọc theo cả hai nhịp nghiêng của cầu thang (bỏ qua phần tay vịn ở chiếu nghỉ).'''
            % (s_htong, s_h1, s_l1, s_d1)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Mô hình hóa nhịp thứ nhất bởi $\\Delta AHB$ vuông tại $H$ (với $BH = %s\\text{ m}$, $AB = %s\\text{ m}$) và nhịp thứ hai bởi $\\Delta CKD$ vuông tại $K$ (với $CK = %s\\text{ m}$).\\\\
Vì hai nhịp cầu thang có cùng độ dốc so với phương ngang nên $\\widehat{BAH} = \\widehat{DCK}$.\\\\
Xét hai tam giác vuông $\\Delta AHB$ (vuông tại $H$) và $\\Delta CKD$ (vuông tại $K$) có $\\widehat{BAH} = \\widehat{DCK}$.\\\\
Vậy $\\Delta AHB \\backsim \\Delta CKD$ (một cặp góc nhọn bằng nhau).
\\item Độ cao của nhịp cầu thang thứ hai là: $DK = %s - %s = %s\\text{ (m)}$.\\\\
Vì $BH = DK = %s\\text{ m}$ và $\\Delta AHB \\backsim \\Delta CKD$ nên tỉ số đồng dạng giữa hai tam giác là $k = \\dfrac{BH}{DK} = 1$.\\\\
Suy ra chiều dài mặt nghiêng của nhịp thứ hai là $CD = AB = %s\\text{ m}$.\\\\
Tổng chiều dài phần tay vịn lắp dọc theo hai nhịp nghiêng là:\\\\
$L = AB + CD = %s + %s = %s\\text{ (m)}$.
\\end{enumEX}'''
            % (hinh_ve, s_h1, s_l1, s_d1, s_htong, s_h1, s_h1, s_h1, s_l1, s_l1, s_l1, s_ltong)
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
