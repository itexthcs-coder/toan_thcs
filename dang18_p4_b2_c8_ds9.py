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


def bt_dang18_p4_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        def fmt_frac(num, den):
            if num == 0:
                return '0'
            if num == den:
                return '1'
            f = Fraction(num, den)
            if f.denominator == 1:
                return str(f.numerator)
            return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

        eq_mode = random.choice(['ax2_bx_c', 'x2_2bx_kc'])
        cond_key = random.choice(['kep', 'phan_biet', 'vo_nghiem', 'co_nghiem'])
        cond_map = {
            'kep': ('có nghiệm kép', '= 0', lambda d: d == 0),
            'phan_biet': ('có hai nghiệm phân biệt', '> 0', lambda d: d > 0),
            'vo_nghiem': ('vô nghiệm', '< 0', lambda d: d < 0),
            'co_nghiem': ('có nghiệm', '\\ge 0', lambda d: d >= 0),
        }
        cond_text, cond_ineq, cond_fn = cond_map[cond_key]

        if eq_mode == 'ax2_bx_c':
            a0 = random.choice([1, 2])
            eq_str = 'x^2 + bx + c = 0' if a0 == 1 else '%sx^2 + bx + c = 0' % a0
            k_rhs = 4 * a0
            delta_sym = '\\Delta'
            delta_expr = 'b^2 - %sc' % k_rhs
            ineq_str = 'b^2 - %sc %s \\Leftrightarrow %sc %s b^2' % (
                k_rhs, cond_ineq, k_rhs,
                {'= 0': '=', '> 0': '<', '< 0': '>', '\\ge 0': '\\le'}[cond_ineq]
            )
            val_fn = lambda b, c: b * b - k_rhs * c
        else:
            k_c = random.choice([1, 2, 3, 4])
            eq_str = 'x^2 + 2bx + c = 0' if k_c == 1 else 'x^2 + 2bx + %sc = 0' % k_c
            k_rhs = k_c
            delta_sym = "\\Delta'"
            delta_expr = 'b^2 - c' if k_c == 1 else 'b^2 - %sc' % k_c
            rhs_term = 'c' if k_c == 1 else '%sc' % k_c
            ineq_str = '%s %s \\Leftrightarrow %s %s b^2' % (
                delta_expr, cond_ineq, rhs_term,
                {'= 0': '=', '> 0': '<', '< 0': '>', '\\ge 0': '\\le'}[cond_ineq]
            )
            val_fn = lambda b, c: b * b - k_c * c

        rows_lines = []
        fav_pairs = []
        for b in range(1, 7):
            c_ok = [c for c in range(1, 7) if cond_fn(val_fn(b, c))]
            for c in c_ok:
                fav_pairs.append((b, c))
            if not c_ok:
                rows_lines.append('- Với $b = %s$: $b^2 = %s$, không có giá trị $c \\in \\{1; 2; 3; 4; 5; 6\\}$ nào thỏa mãn ($0$ kết quả).' % (b, b * b))
            else:
                c_list_str = '; '.join(str(c) for c in c_ok)
                rows_lines.append('- Với $b = %s$: $b^2 = %s$, chọn được $c \\in \\{%s\\}$ ($%s$ kết quả).' % (b, b * b, c_list_str, len(c_ok)))

        total_fav = len(fav_pairs)
        prob_str = fmt_frac(total_fav, 36)
        step_prob = '\\dfrac{%s}{36}' % total_fav if prob_str == '\\dfrac{%s}{36}' % total_fav else '\\dfrac{%s}{36} = %s' % (total_fav, prob_str)

        noidungcauhoi = (
            'Gieo đồng thời hai con xúc xắc cân đối, đồng chất I và II. Gọi $b$ là số chấm xuất hiện trên con xúc xắc I, $c$ là số chấm xuất hiện trên con xúc xắc II. Tính xác suất để phương trình bậc hai $%s$ %s.'
            % (eq_str, cond_text)
        )

        loigiai = (
            'Không gian mẫu $\\Omega$ gồm $6 \\cdot 6 = 36$ cặp số $(b, c)$ đồng khả năng với $b, c \\in \\{1; 2; 3; 4; 5; 6\\}$, suy ra $n(\\Omega) = 36$.\\\\\n'
            'Phương trình bậc hai $%s$ %s khi và chỉ khi:\\\\\n'
            '$$%s = %s %s.$$\n'
            'Ta lần lượt xét các giá trị của $b \\in \\{1; 2; 3; 4; 5; 6\\}$:\\\\\n'
            '%s\\\\\n'
            'Vậy có tất cả $%s$ kết quả thuận lợi.\\\\\n'
            'Xác suất cần tìm là $P = %s$.'
            % (eq_str, cond_text, delta_sym, delta_expr, cond_ineq, '\\\\\n'.join(rows_lines), total_fav, step_prob)
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
