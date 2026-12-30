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


def bt_dang21_p1_b3_c2_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        while True:
            p1 = random.choice([4, 5, 6])
            b1 = random.choice([1, 2, 3])
            c2 = random.choice([1, 2])
            d2 = random.choice([3, 4, 5])
            k_lin = d2 - c2
            p2 = random.choice([4, 5, 6])
            e2 = k_lin - p2
            f2 = random.choice([1, 2, 3])
            q2 = f2 + c2 * d2

            x0 = random.choice([50, 80, 100, 120])

            m_low1 = p1 * (x0 - 1) - b1
            m_high1 = p1 * x0 - b1
            m_low2 = p2 * x0 - q2
            m_high2 = p2 * (x0 + 1) - q2

            m_valid = []
            for m in range(min(m_low1, m_low2) - 2, max(m_high1, m_high2) + 3):
                # BPT 1: p1 * x >= m + b1 ; BPT 2: p2 * x <= m + q2
                sols = [xv for xv in range(x0 - 5, x0 + 6) if p1 * xv >= m + b1 and p2 * xv <= m + q2]
                if sols == [x0]:
                    m_valid.append(m)

            if 3 <= len(m_valid) <= 5:
                break

        dem = len(m_valid)
        bpt1_vp = latex(x**2 + b1)
        bpt2_vp = latex(x**2 + e2 * x + f2)
        bpt1_str = 'x(x + %s) \\ge %s + m' % (p1, bpt1_vp)
        bpt2_str = '(x - %s)(x + %s) \\le %s + m' % (c2, d2, bpt2_vp)

        du = ['$%s$' % dem]
        da = random.choice(du)

        s_vals = [dem - 1, dem + 1, dem + 2, dem + 3, max(1, dem - 2)]
        s = []
        for v in s_vals:
            if v != dem and v > 0:
                cand = '$%s$' % v
                if cand != da and cand not in s:
                    s.append(cand)

        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)

        # Câu hỏi
        noidungcauhoi = ('''Có bao nhiêu giá trị nguyên của tham số $m$ để hai bất phương trình $%s$ và $%s$ có đúng một nghiệm nguyên chung là $%s$?'''
                         % (bpt1_str, bpt2_str, x0))

        # Các đáp án
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)

        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)

        # Nội dung lời giải
        m_min, m_max = min(m_valid), max(m_valid)
        m_list_str = '; '.join(str(v) for v in m_valid)
        loigiai = ('''Ta giải từng bất phương trình:\\\\
- Bất phương trình thứ nhất: $%s \\Leftrightarrow x^2 + %sx \\ge x^2 + %s + m \\Leftrightarrow %sx \\ge m + %s \\Leftrightarrow x \\ge \\dfrac{m + %s}{%s}$.\\\\
- Bất phương trình thứ hai: $%s \\Leftrightarrow x^2 + %sx - %s \\le %s + m \\Leftrightarrow %sx \\le m + %s \\Leftrightarrow x \\le \\dfrac{m + %s}{%s}$.\\\\
Để hai bất phương trình có đúng một nghiệm nguyên chung là $x = %s$ thì:
$$\\begin{cases} %s < \\dfrac{m + %s}{%s} \\le %s \\\\ %s \\le \\dfrac{m + %s}{%s} < %s \\end{cases} \\Leftrightarrow \\begin{cases} %s < m \\le %s \\\\ %s \\le m < %s \\end{cases} \\Leftrightarrow %s \\le m \\le %s.$$
Vì $m \\in \\mathbb{Z}$ nên $m \\in \\{%s\\}$.\\\\
Vậy có $%s$ giá trị nguyên của $m$ thỏa mãn yêu cầu bài toán.'''
                   % (bpt1_str, p1, b1, p1, b1, b1, p1,
                      bpt2_str, k_lin, c2 * d2, bpt2_vp, p2, q2, q2, p2,
                      x0,
                      x0 - 1, b1, p1, x0, x0, q2, p2, x0 + 1,
                      m_low1, m_high1, m_low2, m_high2, m_min, m_max,
                      m_list_str, dem))

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
