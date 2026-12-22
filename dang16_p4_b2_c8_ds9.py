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


def bt_dang16_p4_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    def fmt_frac(num, den):
        fr = Fraction(num, den)
        if fr.denominator == 1:
            return str(fr.numerator)
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    if dang == '1':
        digit_sets = [
            [0, 1, 3, 5, 6],
            [0, 1, 2, 5, 6],
            [0, 2, 3, 4, 5],
            [0, 1, 4, 5, 8],
            [0, 2, 4, 5, 7],
            [0, 1, 2, 3, 5],
            [0, 3, 4, 5, 9]
        ]
        digits = random.choice(digit_sets)
        nonzero = [d for d in digits if d != 0]
        k = len(digits)
        k_nz = len(nonzero)
        omega = [10 * a + b for a in nonzero for b in digits]
        n_omega = len(omega)

        col_spec = '|c|' + 'c|' * k
        header_cells = ' & '.join('$%s$' % d for d in digits)
        rows_tex = []
        for a in nonzero:
            cells = ' & '.join('$%s$' % (10 * a + b) for b in digits)
            rows_tex.append('$%s$ & %s \\\\\n\\hline' % (a, cells))

        bang_mau = (
            '\\begin{center}\n'
            '\\begin{tabular}{%s}\n'
            '\\hline\n'
            'Chục $\\backslash$ Đơn vị & %s \\\\\n'
            '\\hline\n'
            '%s\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (col_spec, header_cells, '\n'.join(rows_tex))

        div_a = random.choice([2, 5])
        if div_a == 5:
            a_desc = 'chia hết cho $5$'
            end_str = '$0$ hoặc $5$'
        else:
            a_desc = 'là số chẵn (chia hết cho $2$)'
            end_digits = [str(d) for d in digits if d % 2 == 0]
            end_str = '$' + '$; $'.join(end_digits) + '$'
        a_nums = [x for x in omega if x % div_a == 0]
        nA = len(a_nums)
        a_str = '; '.join(str(x) for x in a_nums)
        pA_raw = '\\dfrac{%s}{%s}' % (nA, n_omega)
        pA_simp = fmt_frac(nA, n_omega)
        pA_tex = pA_raw if pA_raw == pA_simp else '%s = %s' % (pA_raw, pA_simp)

        cmp_mode = random.choice(['lt', 'gt'])
        if cmp_mode == 'lt':
            b_desc = 'có chữ số hàng chục nhỏ hơn chữ số hàng đơn vị'
            b_lines = []
            nB = 0
            for a in nonzero:
                bs = [10 * a + b for b in digits if a < b]
                if bs:
                    nB += len(bs)
                    b_lines.append('- Hàng chục là $%s$: $%s$ ($%s$ số).' % (a, '; '.join(str(v) for v in bs), len(bs)))
        else:
            b_desc = 'có chữ số hàng chục lớn hơn chữ số hàng đơn vị'
            b_lines = []
            nB = 0
            for a in nonzero:
                bs = [10 * a + b for b in digits if a > b]
                if bs:
                    nB += len(bs)
                    b_lines.append('- Hàng chục là $%s$: $%s$ ($%s$ số).' % (a, '; '.join(str(v) for v in bs), len(bs)))
        b_detail = '\\\\\n'.join(b_lines)
        pB_raw = '\\dfrac{%s}{%s}' % (nB, n_omega)
        pB_simp = fmt_frac(nB, n_omega)
        pB_tex = pB_raw if pB_raw == pB_simp else '%s = %s' % (pB_raw, pB_simp)

        digits_str = '; '.join(str(d) for d in digits)
        nonzero_str = '; '.join(str(d) for d in nonzero)

        noidungcauhoi = (
            'Từ các chữ số $%s$, lập ngẫu nhiên một số tự nhiên có hai chữ số (hai chữ số có thể giống nhau). Tính xác suất của các biến cố:\\\\\n'
            'a) $A$: ``Số lập được %s\'\';\\\\\n'
            'b) $B$: ``Số lập được %s\'\'.'
        ) % (digits_str, a_desc, b_desc)

        loigiai = (
            'Chữ số hàng chục có $%s$ cách chọn ($\\in \\{%s\\}$), chữ số hàng đơn vị có $%s$ cách chọn ($\\in \\{%s\\}$). Ta lập bảng liệt kê không gian mẫu $\\Omega$:%s\n'
            'Không gian mẫu $\\Omega$ gồm $%s \\cdot %s = %s$ số tự nhiên có hai chữ số đồng khả năng nên $n(\\Omega) = %s$.\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Số %s có tận cùng là %s, gồm $%s$ số là $%s$, suy ra $n(A) = %s$.\\\\\n'
            'Vậy xác suất của biến cố $A$ là $P(A) = %s$.\n'
            '\\item Các số %s gồm:\\\\\n'
            '%s\\\\\n'
            'Suy ra $n(B) = %s$. Vậy xác suất của biến cố $B$ là $P(B) = %s$.\n'
            '\\end{enumEX}'
        ) % (k_nz, nonzero_str, k, digits_str, bang_mau, k_nz, k, n_omega, n_omega, a_desc, end_str, nA, a_str, nA, pA_tex, b_desc, b_detail, nB, pB_tex)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
