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


def bt_dang20_p4_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        def fmt_frac(num, den):
            f = Fraction(num, den)
            if f.denominator == 1:
                return str(f.numerator)
            return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

        p1 = random.choice([40, 50, 60])
        p2 = random.choice([25, 30])
        p3 = random.choice([10, 15, 20])
        n1, n2, n3 = random.choice([(1, 1, 2), (1, 2, 1), (1, 1, 3), (1, 2, 2), (2, 1, 2)])
        total_v = n1 + n2 + n3

        vouchers = []
        for p, cnt in [(p1, n1), (p2, n2), (p3, n3)]:
            if cnt == 1:
                vouchers.append(('P_{%s}' % p, p))
            else:
                for idx in range(1, cnt + 1):
                    vouchers.append(('P_{%s}^{(%s)}' % (p, idx), p))

        pairs = list(combinations(vouchers, 2))
        n_omega = len(pairs)
        sums = sorted(set(v_a[1] + v_b[1] for v_a, v_b in pairs))
        T = random.choice(sums[1:])

        v_desc = ', '.join('$%s$ (giảm $%s\\%%$)' % (v[0], v[1]) for v in vouchers)
        omega_str = '; '.join('\\{%s, %s\\}' % (v_a[0], v_b[0]) for v_a, v_b in pairs)

        lines = []
        fav_count = 0
        for v_a, v_b in pairs:
            s = v_a[1] + v_b[1]
            if s >= T:
                fav_count += 1
                lines.append('- $\\{%s, %s\\}$: $%s\\%% + %s\\%% = %s\\%% \\ge %s\\%%$ (thỏa mãn).' % (v_a[0], v_b[0], v_a[1], v_b[1], s, T))
            else:
                lines.append('- $\\{%s, %s\\}$: $%s\\%% + %s\\%% = %s\\%% < %s\\%%$.' % (v_a[0], v_b[0], v_a[1], v_b[1], s, T))

        p_str = fmt_frac(fav_count, n_omega)
        p_step = '\\dfrac{%s}{%s}' % (fav_count, n_omega) if p_str == '\\dfrac{%s}{%s}' % (fav_count, n_omega) else '\\dfrac{%s}{%s} = %s' % (fav_count, n_omega, p_str)

        noidungcauhoi = (
            'Trong một chương trình tri ân khách hàng, hộp quà có $%s$ phiếu ưu đãi cùng kích thước gồm: $%s$ phiếu giảm $%s\\%%$, $%s$ phiếu giảm $%s\\%%$ và $%s$ phiếu giảm $%s\\%%$. Một khách hàng được bốc ngẫu nhiên đồng thời $2$ phiếu từ hộp quà đó. Tính xác suất để tổng mức giảm giá trên hai phiếu mà khách hàng bốc được ít nhất là $%s\\%%$.'
            % (total_v, n1, p1, n2, p2, n3, p3, T)
        )

        loigiai = (
            'Kí hiệu $%s$ phiếu ưu đãi là: %s.\\\\\n'
            'Vì bốc đồng thời $2$ phiếu nên không phân biệt thứ tự. Không gian mẫu $\\Omega$ gồm $%s$ kết quả đồng khả năng:\\\\\n'
            '$\\Omega = \\{%s\\}$, suy ra $n(\\Omega) = %s$.\\\\\n'
            'Ta tính tổng mức giảm giá của từng cặp phiếu:\\\\\n'
            '%s\\\\\n'
            'Vậy có $%s$ kết quả thuận lợi. Xác suất cần tìm là $P = %s$.'
            % (total_v, v_desc, n_omega, omega_str, n_omega, '\\\\\n'.join(lines), fav_count, p_step)
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
