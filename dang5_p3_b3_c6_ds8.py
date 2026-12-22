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
def bt_dang5_p3_b3_c6_ds8(self):
    # Dạng 5: Tính tổng dãy phân thức sai phân có mẫu là tích hai nhị thức cách đều
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo = [
            (2, 4, 1, 2),
            (2, 3, 1, 4),
            (1, 3, 1, 1),
            (1, 3, 1, 2),
            (1, 4, 1, 1),
            (2, 3, 2, 2),
            (2, 4, 2, 2),
            (3, 3, 1, 1),
            (2, 4, 3, 2),
            (2, 4, 3, 12),
            (2, 3, 3, 4),
            (1, 3, 2, 2),
            (1, 3, 2, 1),
            (1, 4, 2, 1),
            (1, 4, 2, 4),
            (2, 4, 5, 2)
        ]
        d_step, so_hang, k_mul, x_val = random.choice(bo)
        num_term = k_mul * d_step

        def fmt_lin(offset):
            return 'x' if offset == 0 else '(x + %d)' % offset

        def fmt_lin_plain(offset):
            return 'x' if offset == 0 else 'x + %d' % offset

        terms = []
        split_terms = []
        dk_vals = []
        for i in range(so_hang):
            o1 = i * d_step
            o2 = (i + 1) * d_step
            terms.append('\\dfrac{%d}{%s%s}' % (num_term, fmt_lin(o1), fmt_lin(o2)))
            split_terms.append('\\left(\\dfrac{%d}{%s} - \\dfrac{%d}{%s}\\right)' % (k_mul, fmt_lin_plain(o1), k_mul, fmt_lin_plain(o2)))
            dk_vals.append(str(-o1))
        dk_vals.append(str(-so_hang * d_step))

        bt_str = ' + '.join(terms)
        dk_str = 'x \\neq ' + ', '.join(dk_vals)
        end_offset = so_hang * d_step
        buoc_tach = ' + '.join(split_terms) + ' = \\dfrac{%d}{x} - \\dfrac{%d}{x + %d}' % (k_mul, k_mul, end_offset)

        res_frac = Fraction(k_mul, x_val) - Fraction(k_mul, x_val + end_offset)
        dec_val = Decimal(res_frac.numerator) / Decimal(res_frac.denominator)
        s_dec = format(dec_val.normalize(), 'f')
        if '.' in s_dec:
            s_dec = s_dec.rstrip('0').rstrip('.')
        kq_str = s_dec.replace('.', ',')

        if res_frac.denominator == 1:
            buoc_tinh = '\\dfrac{%d}{%d} - \\dfrac{%d}{%d} = %s' % (k_mul, x_val, k_mul, x_val + end_offset, kq_str)
        else:
            buoc_tinh = '\\dfrac{%d}{%d} - \\dfrac{%d}{%d} = \\dfrac{%d}{%d} = %s' % (
                k_mul, x_val, k_mul, x_val + end_offset, res_frac.numerator, res_frac.denominator, kq_str
            )

        noidungcauhoi = ('Tính giá trị của biểu thức $D = %s$ tại $x = %s$.' % (bt_str, x_val))

        loigiai = ('Điều kiện xác định: $%s$.\\\\'
                   'Sử dụng công thức tách $\\dfrac{%d}{A(A + %d)} = \\dfrac{%d}{A} - \\dfrac{%d}{A + %d}$, ta có:\\\\'
                   '$$D = %s.$$\\\\'
                   'Thay $x = %s$ vào biểu thức rút gọn, ta được $D = %s$.'
                   % (dk_str, num_term, d_step, k_mul, k_mul, d_step, buoc_tach, x_val, buoc_tinh))

        dapan = '\\shortans[0]{$%s$}\n' % str(kq_str)
        
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
