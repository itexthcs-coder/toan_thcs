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


def bt_dang4_p4_b2_c8_ds9(self):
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

        def fmt_frac(num, den):
            if num == 0:
                return '0'
            f = Fraction(num, den)
            if f.denominator == 1:
                return str(f.numerator)
            return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

        while True:
            A = sorted(random.sample(range(1, 10), 3))
            B = sorted(random.sample(range(1, 10), 3))
            omega = [10 * x + y for x in A for y in B]
            div_valid = [(d, [v for v in omega if v % d == 0]) for d in [3, 4, 5, 6, 9]]
            div_valid = [(d, lst) for d, lst in div_valid if 0 < len(lst) < 9]
            if div_valid:
                break

        d_div, fav_m = random.choice(div_valid)
        squares = [16, 25, 36, 49, 64, 81]
        b_mode = random.choice(['square', 'prime'])
        if b_mode == 'square':
            b_desc = 'là một số chính phương'
            fav_n = [v for v in omega if v in squares]
        else:
            b_desc = 'là một số nguyên tố'
            fav_n = [v for v in omega if is_prime_int(v)]

        header = 'Hộp I $\\backslash$ Hộp II & ' + ' & '.join('$%s$' % y for y in B) + ' \\\\'
        rows = [header, '\\hline']
        for x_val in A:
            row_cells = ['$%s$' % x_val] + ['$%s$' % (10 * x_val + y) for y in B]
            rows.append(' & '.join(row_cells) + ' \\\\')
            rows.append('\\hline')

        bang_mau = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            '%s\n'
            '\\end{tabular}\n'
            '\\end{center}'
            % ('\n'.join(rows))
        )

        a_str = '; '.join(str(v) for v in A)
        b_str = '; '.join(str(v) for v in B)
        omega_str = '; '.join(str(v) for v in omega)
        pm_str = fmt_frac(len(fav_m), 9)
        pm_step = '\\dfrac{%s}{9}' % len(fav_m) if pm_str == '\\dfrac{%s}{9}' % len(fav_m) else '\\dfrac{%s}{9} = %s' % (len(fav_m), pm_str)
        pn_str = fmt_frac(len(fav_n), 9)
        if len(fav_n) == 0:
            pn_step = '\\dfrac{0}{9} = 0'
            if b_mode == 'square':
                sol_n = (
                    'Trong tập $\\Omega$ không có số nào là số chính phương (các số chính phương có hai chữ số là $16; 25; 36; 49; 64; 81$), suy ra $n(N) = 0$.\\\\\n'
                    'Vậy xác suất của biến cố $N$ là $P(N) = %s$.' % pn_step
                )
            else:
                sol_n = (
                    'Trong tập $\\Omega$ không có số nào là số nguyên tố, suy ra $n(N) = 0$.\\\\\n'
                    'Vậy xác suất của biến cố $N$ là $P(N) = %s$.' % pn_step
                )
        else:
            pn_step = '\\dfrac{%s}{9}' % len(fav_n) if pn_str == '\\dfrac{%s}{9}' % len(fav_n) else '\\dfrac{%s}{9} = %s' % (len(fav_n), pn_str)
            sol_n = (
                'Các số %s trong $\\Omega$ là $%s$, suy ra $n(N) = %s$.\\\\\n'
                'Vậy xác suất của biến cố $N$ là $P(N) = \\dfrac{n(N)}{n(\\Omega)} = %s$.'
                % (b_desc.replace('là một ', ''), '; '.join(str(v) for v in fav_n), len(fav_n), pn_step)
            )

        noidungcauhoi = (
            'Hộp I chứa $3$ tấm thẻ ghi các số $%s$. Hộp II chứa $3$ tấm thẻ ghi các số $%s$. Rút ngẫu nhiên từ mỗi hộp một tấm thẻ rồi ghép thành số có hai chữ số với chữ số rút từ hộp I làm hàng chục. Tính xác suất của các biến cố:\\\\\n'
            'a) $M$: ``Số tạo thành chia hết cho $%s$\'\';\\\\\n'
            'b) $N$: ``Số tạo thành %s\'\'.'
            % (a_str, b_str, d_div, b_desc)
        )

        loigiai = (
            'Ta lập bảng liệt kê tất cả các số có hai chữ số được tạo thành:%s\n'
            'Không gian mẫu $\\Omega = \\{%s\\}$ gồm $9$ số đồng khả năng nên $n(\\Omega) = 9$.\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Các số chia hết cho $%s$ trong $\\Omega$ là $%s$, suy ra $n(M) = %s$.\\\\\n'
            'Vậy xác suất của biến cố $M$ là $P(M) = \\dfrac{n(M)}{n(\\Omega)} = %s$.\n'
            '\\item %s\n'
            '\\end{enumEX}'
            % (bang_mau, omega_str, d_div, '; '.join(str(v) for v in fav_m), len(fav_m), pm_step, sol_n)
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
