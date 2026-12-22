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


def bt_dang8_p4_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        def is_prime_int(n):
            if n < 2:
                return False
            for i in range(2, int(n ** 0.5) + 1):
                if n % i == 0:
                    return False
            return True

        def is_square_int(n):
            r = int(n ** 0.5)
            return r * r == n

        def fmt_frac(num, den):
            f = Fraction(num, den)
            if f.denominator == 1:
                return str(f.numerator)
            return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

        while True:
            m, k = random.choice([(3, 3), (3, 4), (4, 3), (4, 4)])
            A = sorted(random.sample(range(1, 10), m))
            B = sorted(random.sample(range(1, 10), k))
            pairs = [(x_v, y_v) for x_v in A for y_v in B]
            total = m * k
            sums_count = Counter(p[0] + p[1] for p in pairs)
            target_opts = [s for s, cnt in sums_count.items() if 2 <= cnt < total]
            if not target_opts:
                target_opts = [s for s, cnt in sums_count.items() if 1 <= cnt < total]
            ev_b_cands = [
                ('Tổng nhận được là một số nguyên tố',
                 'tổng là số nguyên tố',
                 [p for p in pairs if is_prime_int(p[0] + p[1])]),
                ('Tổng nhận được là một số chính phương',
                 'tổng là số chính phương',
                 [p for p in pairs if is_square_int(p[0] + p[1])]),
                ('Tổng nhận được chia hết cho $3$',
                 'tổng chia hết cho $3$',
                 [p for p in pairs if (p[0] + p[1]) % 3 == 0]),
                ('Tổng nhận được chia hết cho $5$',
                 'tổng chia hết cho $5$',
                 [p for p in pairs if (p[0] + p[1]) % 5 == 0]),
            ]
            ev_b_valid = [ev for ev in ev_b_cands if 0 < len(ev[2]) < total]
            if target_opts and ev_b_valid:
                break

        S_target = random.choice(target_opts)
        fav_e = [p for p in pairs if p[0] + p[1] == S_target]
        ev_b_title, ev_b_note, fav_f = random.choice(ev_b_valid)
        f_vals = sorted(set(p[0] + p[1] for p in fav_f))

        col_spec = '|c|' + 'c|' * k
        header = 'Túi I $\\backslash$ Túi II & ' + ' & '.join('$%s$' % y_v for y_v in B) + ' \\\\'
        rows = [header, '\\hline']
        for x_v in A:
            row_cells = ['$%s$' % x_v] + ['$(%s, %s)$' % (x_v, y_v) for y_v in B]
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

        pe_str = fmt_frac(len(fav_e), total)
        pe_step = '\\dfrac{%s}{%s}' % (len(fav_e), total) if pe_str == '\\dfrac{%s}{%s}' % (len(fav_e), total) else '\\dfrac{%s}{%s} = %s' % (len(fav_e), total, pe_str)
        pf_str = fmt_frac(len(fav_f), total)
        pf_step = '\\dfrac{%s}{%s}' % (len(fav_f), total) if pf_str == '\\dfrac{%s}{%s}' % (len(fav_f), total) else '\\dfrac{%s}{%s} = %s' % (len(fav_f), total, pf_str)

        noidungcauhoi = (
            'Túi I chứa $%s$ tấm thẻ đánh số $%s$. Túi II chứa $%s$ tấm thẻ đánh số $%s$. Rút ngẫu nhiên từ mỗi túi một tấm thẻ và cộng hai số ghi trên hai tấm thẻ lại với nhau. Tính xác suất của các biến cố:\\\\\n'
            'a) $E$: ``Tổng nhận được bằng $%s$\'\';\\\\\n'
            'b) $F$: ``%s\'\'.'
            % (m, '; '.join(str(v) for v in A), k, '; '.join(str(v) for v in B), S_target, ev_b_title)
        )

        loigiai = (
            'Ta lập bảng liệt kê các kết quả có thể của phép thử:%s\n'
            'Không gian mẫu $\\Omega$ gồm $%s \\cdot %s = %s$ cặp số đồng khả năng nên $n(\\Omega) = %s$.\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Các kết quả thuận lợi cho biến cố $E$ (tổng bằng $%s$) là $%s$, suy ra $n(E) = %s$.\\\\\n'
            'Vậy xác suất của biến cố $E$ là $P(E) = \\dfrac{n(E)}{n(\\Omega)} = %s$.\n'
            '\\item Các kết quả có %s ($%s$) gồm $%s$ cặp: $%s$, suy ra $n(F) = %s$.\\\\\n'
            'Vậy xác suất của biến cố $F$ là $P(F) = \\dfrac{n(F)}{n(\\Omega)} = %s$.\n'
            '\\end{enumEX}'
            % (bang_mau, m, k, total, total,
               S_target, '; '.join('(%s, %s)' % p for p in fav_e), len(fav_e), pe_step,
               ev_b_note, '; '.join(str(v) for v in f_vals), len(fav_f), '; '.join('(%s, %s)' % p for p in fav_f), len(fav_f), pf_step)
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
