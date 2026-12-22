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


def bt_dang19_p4_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        def gametes(g_a, g_b):
            a_list = ['A', 'a'] if g_a == 'Aa' else ([g_a[0]] if g_a[0] == g_a[1] else list(g_a))
            b_list = ['B', 'b'] if g_b == 'Bb' else ([g_b[0]] if g_b[0] == g_b[1] else list(g_b))
            return [(x, y) for x in a_list for y in b_list]

        def fmt_frac(num, den):
            f = Fraction(num, den)
            if f.denominator == 1:
                return str(f.numerator)
            return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

        crosses = [
            (('Aa', 'Bb'), ('Aa', 'Bb')),
            (('Aa', 'Bb'), ('Aa', 'bb')),
            (('Aa', 'Bb'), ('aa', 'Bb')),
            (('AA', 'Bb'), ('Aa', 'Bb')),
            (('Aa', 'BB'), ('Aa', 'Bb')),
            (('Aa', 'bb'), ('aa', 'Bb')),
        ]
        p1, p2 = random.choice(crosses)
        g1 = gametes(p1[0], p1[1])
        g2 = gametes(p2[0], p2[1])
        p1_str = '(%s, %s)' % (p1[0], p1[1])
        p2_str = '(%s, %s)' % (p2[0], p2[1])
        g1_str = '; '.join('(%s, %s)' % g for g in g1)
        g2_str = '; '.join('(%s, %s)' % g for g in g2)

        col_spec = '|c|' + 'c|' * len(g2)
        header = 'Bố $\\backslash$ Mẹ & ' + ' & '.join('$(%s, %s)$' % g for g in g2) + ' \\\\'
        rows = [header, '\\hline']
        offspring = []
        for ga in g1:
            row_cells = ['$(%s, %s)$' % ga]
            for gb in g2:
                offspring.append((ga[0], gb[0], ga[1], gb[1]))
                row_cells.append('$(%s%s, %s%s)$' % (ga[0], gb[0], ga[1], gb[1]))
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

        def is_homo_both(o):
            return o[0] == o[1] and o[2] == o[3]

        def is_hetero_both(o):
            return o[0] != o[1] and o[2] != o[3]

        def is_yellow_smooth(o):
            return ('A' in (o[0], o[1])) and ('B' in (o[2], o[3]))

        def is_yellow_smooth_nonpure(o):
            return is_yellow_smooth(o) and not (o[0] == 'A' and o[1] == 'A' and o[2] == 'B' and o[3] == 'B')

        def is_one_dom(o):
            dom_a = ('A' in (o[0], o[1]))
            dom_b = ('B' in (o[2], o[3]))
            return dom_a != dom_b

        candidates = [
            ('Thuần chủng cả hai cặp gene (tức cả hai cặp gene đều đồng hợp trội hoặc đồng hợp lặn)',
             'thuần chủng cả hai cặp gene',
             [o for o in offspring if is_homo_both(o)]),
            ('Dị hợp cả hai cặp gene',
             'dị hợp cả hai cặp gene',
             [o for o in offspring if is_hetero_both(o)]),
            ('Mang kiểu hình hạt vàng và trơn',
             'có kiểu hình hạt vàng và trơn',
             [o for o in offspring if is_yellow_smooth(o)]),
            ('Mang kiểu hình hạt vàng và trơn nhưng không thuần chủng',
             'có kiểu hình hạt vàng và trơn nhưng không thuần chủng',
             [o for o in offspring if is_yellow_smooth_nonpure(o)]),
            ('Mang đúng một tính trạng trội và một tính trạng lặn',
             'mang đúng một tính trạng trội và một tính trạng lặn',
             [o for o in offspring if is_one_dom(o)]),
        ]
        valid = [c for c in candidates if 0 < len(c[2]) < total]
        ev_a, ev_b = random.sample(valid, 2)

        def fmt_off(lst):
            return '; '.join('(%s%s, %s%s)' % o for o in lst)

        pa_str = fmt_frac(len(ev_a[2]), total)
        pb_str = fmt_frac(len(ev_b[2]), total)
        pa_step = '\\dfrac{%s}{%s}' % (len(ev_a[2]), total) if pa_str == '\\dfrac{%s}{%s}' % (len(ev_a[2]), total) else '\\dfrac{%s}{%s} = %s' % (len(ev_a[2]), total, pa_str)
        pb_step = '\\dfrac{%s}{%s}' % (len(ev_b[2]), total) if pb_str == '\\dfrac{%s}{%s}' % (len(ev_b[2]), total) else '\\dfrac{%s}{%s} = %s' % (len(ev_b[2]), total, pb_str)

        noidungcauhoi = (
            'Ở đậu Hà Lan, allele trội $A$ quy định hạt vàng, allele lặn $a$ quy định hạt xanh; allele trội $B$ quy định hạt trơn, allele lặn $b$ quy định hạt nhăn. Cho lai cây bố có kiểu gene $%s$ với cây mẹ có kiểu gene $%s$. Cây con nhận ngẫu nhiên một giao tử từ bố và một giao tử từ mẹ. Tính xác suất để cây con sinh ra:\\\\\n'
            'a) %s;\\\\\n'
            'b) %s.'
            % (p1_str, p2_str, ev_a[0], ev_b[0])
        )

        loigiai = (
            'Cây bố $%s$ tạo ra $%s$ loại giao tử đồng khả năng là $%s$; cây mẹ $%s$ tạo ra $%s$ loại giao tử đồng khả năng là $%s$. Ta lập bảng tổ hợp kiểu gene đời con:%s\n'
            'Không gian mẫu $\\Omega$ gồm $%s \\cdot %s = %s$ tổ hợp kiểu gene đồng khả năng nên $n(\\Omega) = %s$.\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Cây con %s ứng với $%s$ kết quả: $%s$, suy ra $n(A) = %s$.\\\\\n'
            'Vậy xác suất của biến cố $A$ là $P(A) = %s$.\n'
            '\\item Cây con %s ứng với $%s$ kết quả: $%s$, suy ra $n(B) = %s$.\\\\\n'
            'Vậy xác suất của biến cố $B$ là $P(B) = %s$.\n'
            '\\end{enumEX}'
            % (p1_str, len(g1), g1_str, p2_str, len(g2), g2_str, bang_mau,
               len(g1), len(g2), total, total,
               ev_a[1], len(ev_a[2]), fmt_off(ev_a[2]), len(ev_a[2]), pa_step,
               ev_b[1], len(ev_b[2]), fmt_off(ev_b[2]), len(ev_b[2]), pb_step)
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
