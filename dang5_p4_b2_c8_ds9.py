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


def bt_dang5_p4_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        def gametes(g_b, g_l):
            b_list = ['B', 'b'] if g_b == 'Bb' else [g_b[0]]
            l_list = ['L', 'l'] if g_l == 'Ll' else [g_l[0]]
            return [(x, y) for x in b_list for y in l_list]

        def fmt_pair(x1, x2):
            if x1 == x2:
                return x1 + x2
            return x1.upper() + x2.lower() if x1.isupper() else x2.upper() + x1.lower()

        def fmt_frac(num, den):
            f = Fraction(num, den)
            if f.denominator == 1:
                return str(f.numerator)
            return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

        crosses = [
            (('Bb', 'll'), ('bb', 'Ll')),
            (('Bb', 'Ll'), ('bb', 'Ll')),
            (('Bb', 'Ll'), ('Bb', 'll')),
            (('BB', 'Ll'), ('Bb', 'll')),
            (('Bb', 'LL'), ('bb', 'Ll')),
        ]
        p1, p2 = random.choice(crosses)
        g1 = gametes(p1[0], p1[1])
        g2 = gametes(p2[0], p2[1])
        p1_str = '(%s, %s)' % (p1[0], p1[1])
        p2_str = '(%s, %s)' % (p2[0], p2[1])
        g1_str = '; '.join('(%s, %s)' % g for g in g1)
        g2_str = '; '.join('(%s, %s)' % g for g in g2)

        col_spec = '|c|' + 'c|' * len(g2)
        header = 'Thỏ bố $\\backslash$ Thỏ mẹ & ' + ' & '.join('$(%s, %s)$' % g for g in g2) + ' \\\\'
        rows = [header, '\\hline']
        offspring = []
        for ga in g1:
            row_cells = ['$(%s, %s)$' % ga]
            for gb in g2:
                g_str = '(%s, %s)' % (fmt_pair(ga[0], gb[0]), fmt_pair(ga[1], gb[1]))
                offspring.append((ga[0], gb[0], ga[1], gb[1], g_str))
                row_cells.append('$%s$' % g_str)
            rows.append(' & '.join(row_cells) + ' \\\\')
            rows.append('\\hline')

        bang_mau = (
            '\\begin{center}\n'
            '\\begin{tabular}{%s}\n'
            '\\hline\n'
            '%s\n'
            '\\end{tabular}\n'
            '\\end{center}'
            % (col_spec, '\n'.join(rows))
        )

        total = len(offspring)
        omega_str = '; '.join(o[4] for o in offspring)

        phenos = [
            ('Lông đen và ngắn', 'lông đen và ngắn (chứa cả allele trội $B$ và allele trội $L$)',
             [o for o in offspring if ('B' in (o[0], o[1])) and ('L' in (o[2], o[3]))]),
            ('Lông đen và dài', 'lông đen và dài (chứa allele trội $B$ và đồng hợp lặn $ll$)',
             [o for o in offspring if ('B' in (o[0], o[1])) and o[2] == 'l' and o[3] == 'l']),
            ('Lông trắng và ngắn', 'lông trắng và ngắn (đồng hợp lặn $bb$ và chứa allele trội $L$)',
             [o for o in offspring if o[0] == 'b' and o[1] == 'b' and ('L' in (o[2], o[3]))]),
            ('Lông trắng và dài', 'lông trắng và dài (đồng hợp lặn $bb$ và $ll$)',
             [o for o in offspring if o[0] == 'b' and o[1] == 'b' and o[2] == 'l' and o[3] == 'l']),
        ]
        valid = [ph for ph in phenos if 0 < len(ph[2]) < total]
        ph_a, ph_b = random.sample(valid, 2)

        def step_prob(k):
            p = fmt_frac(k, total)
            return '\\dfrac{%s}{%s}' % (k, total) if p == '\\dfrac{%s}{%s}' % (k, total) else '\\dfrac{%s}{%s} = %s' % (k, total, p)

        noidungcauhoi = (
            'Ở một loài thỏ, allele trội $B$ quy định lông đen, allele lặn $b$ quy định lông trắng; allele trội $L$ quy định lông ngắn, allele lặn $l$ quy định lông dài. Khi cho lai thỏ đực có kiểu gene $%s$ với thỏ cái có kiểu gene $%s$, thỏ con nhận ngẫu nhiên một giao tử từ bố và một giao tử từ mẹ. Tính xác suất để thỏ con sinh ra có kiểu hình:\\\\\n'
            'a) %s;\\\\\n'
            'b) %s.'
            % (p1_str, p2_str, ph_a[0], ph_b[0])
        )

        loigiai = (
            'Thỏ bố $%s$ tạo $%s$ loại giao tử là $%s$; thỏ cái $%s$ tạo $%s$ loại giao tử là $%s$. Ta lập bảng tổ hợp kiểu gene đời con:%s\n'
            'Không gian mẫu $\\Omega = \\{%s\\}$ gồm $%s$ tổ hợp kiểu gene đồng khả năng nên $n(\\Omega) = %s$.\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Thỏ con có kiểu hình %s ứng với $%s$ kết quả thuận lợi là $%s$.\\\\\n'
            'Vậy xác suất cần tìm là $P = %s$.\n'
            '\\item Thỏ con có kiểu hình %s ứng với $%s$ kết quả thuận lợi là $%s$.\\\\\n'
            'Vậy xác suất cần tìm là $P = %s$.\n'
            '\\end{enumEX}'
            % (p1_str, len(g1), g1_str, p2_str, len(g2), g2_str, bang_mau,
               omega_str, total, total,
               ph_a[1], len(ph_a[2]), '; '.join(o[4] for o in ph_a[2]), step_prob(len(ph_a[2])),
               ph_b[1], len(ph_b[2]), '; '.join(o[4] for o in ph_b[2]), step_prob(len(ph_b[2])))
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
