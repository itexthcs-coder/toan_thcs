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


def bt_dang11_p4_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    def fmt_frac(num, den):
        fr = Fraction(num, den)
        if fr.denominator == 1:
            return str(fr.numerator)
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    if dang == '1':
        dice_pairs = [(a, b) for a in range(1, 7) for b in range(1, 7)]
        d_sum = random.choice([3, 4, 5, 6])
        valid_sums = [s for s in range(2, 13) if s % d_sum == 0]
        sum_lines = []
        nA = 0
        for s in valid_sums:
            pairs_s = [(a, b) for a, b in dice_pairs if a + b == s]
            nA += len(pairs_s)
            p_str = '; '.join('(%s, %s)' % (a, b) for a, b in pairs_s)
            sum_lines.append('- Với $a + b = %s$: có $%s$ cặp là $%s$.' % (s, len(pairs_s), p_str))
        sum_detail = '\\\\\n'.join(sum_lines)
        pA_raw = '\\dfrac{%s}{36}' % nA
        pA_simp = fmt_frac(nA, 36)
        pA_str = pA_raw if pA_raw == pA_simp else '%s = %s' % (pA_raw, pA_simp)

        b_type = random.choice(['square', 'prime', 'odd', 'div9', 'div5'])
        if b_type == 'square':
            b_title = 'Tích số chấm xuất hiện trên hai con xúc xắc là một số chính phương'
            targets = [1, 4, 9, 16, 25, 36]
            b_intro = 'Tích số chấm $a \\cdot b \\in \\{1; 2; \\dots; 36\\}$ là một số chính phương khi $a \\cdot b \\in \\{1; 4; 9; 16; 25; 36\\}$:'
        elif b_type == 'prime':
            b_title = 'Tích số chấm xuất hiện trên hai con xúc xắc là một số nguyên tố'
            targets = [2, 3, 5]
            b_intro = 'Tích số chấm $a \\cdot b$ là số nguyên tố khi một mặt bằng $1$ và mặt kia là số nguyên tố ($2; 3; 5$), tức $a \\cdot b \\in \\{2; 3; 5\\}$:'
        elif b_type == 'odd':
            b_title = 'Tích số chấm xuất hiện trên hai con xúc xắc là một số lẻ'
            targets = [1, 3, 5, 9, 15, 25]
            b_intro = 'Tích số chấm $a \\cdot b$ là số lẻ khi cả $a$ và $b$ đều lẻ ($a, b \\in \\{1; 3; 5\\}$), tức $a \\cdot b \\in \\{1; 3; 5; 9; 15; 25\\}$:'
        elif b_type == 'div9':
            b_title = 'Tích số chấm xuất hiện trên hai con xúc xắc chia hết cho $9$'
            targets = [9, 18, 36]
            b_intro = 'Tích số chấm $a \\cdot b \\in \\{1; 2; \\dots; 36\\}$ chia hết cho $9$ khi $a \\cdot b \\in \\{9; 18; 36\\}$:'
        else:
            b_title = 'Tích số chấm xuất hiện trên hai con xúc xắc chia hết cho $5$'
            targets = [5, 10, 15, 20, 25, 30]
            b_intro = 'Tích số chấm $a \\cdot b \\in \\{1; 2; \\dots; 36\\}$ chia hết cho $5$ khi ít nhất một mặt bằng $5$, tức $a \\cdot b \\in \\{5; 10; 15; 20; 25; 30\\}$:'

        b_lines = []
        nB = 0
        for t_val in targets:
            pairs_t = [(a, b) for a, b in dice_pairs if a * b == t_val]
            if pairs_t:
                nB += len(pairs_t)
                p_str = '; '.join('(%s, %s)' % (a, b) for a, b in pairs_t)
                b_lines.append('- Với $a \\cdot b = %s$: có $%s$ cặp là $%s$.' % (t_val, len(pairs_t), p_str))
        b_detail = '\\\\\n'.join(b_lines)
        pB_raw = '\\dfrac{%s}{36}' % nB
        pB_simp = fmt_frac(nB, 36)
        pB_str = pB_raw if pB_raw == pB_simp else '%s = %s' % (pB_raw, pB_simp)

        noidungcauhoi = (
            'Gieo đồng thời hai con xúc xắc cân đối và đồng chất I và II. Tính xác suất của các biến cố sau:\\\\\n'
            'a) $A$: ``Tổng số chấm xuất hiện trên hai con xúc xắc chia hết cho $%s$\'\';\\\\\n'
            'b) $B$: ``%s\'\'.'
        ) % (d_sum, b_title)

        loigiai = (
            'Không gian mẫu $\\Omega$ gồm $6 \\cdot 6 = 36$ cặp số $(a, b)$ đồng khả năng với $a, b \\in \\{1; 2; 3; 4; 5; 6\\}$, suy ra $n(\\Omega) = 36$.\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Tổng số chấm $a + b \\in \\{2; 3; \\dots; 12\\}$ chia hết cho $%s$ khi $a + b \\in \\{%s\\}$:\\\\\n'
            '%s\\\\\n'
            'Suy ra $n(A) = %s$. Vậy xác suất của biến cố $A$ là $P(A) = %s$.\n'
            '\\item %s\\\\\n'
            '%s\\\\\n'
            'Suy ra $n(B) = %s$. Vậy xác suất của biến cố $B$ là $P(B) = %s$.\n'
            '\\end{enumEX}'
        ) % (d_sum, '; '.join(str(s) for s in valid_sums), sum_detail, nA, pA_str, b_intro, b_detail, nB, pB_str)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
