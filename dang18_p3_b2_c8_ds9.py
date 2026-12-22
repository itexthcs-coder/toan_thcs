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


def bt_dang18_p3_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        # Chọn cấu hình (n, k) sao cho xác suất luôn là số thập phân hữu hạn <= 4 kí tự
        configs = [
            (6, 2, 'dice'),
            (5, 1, 'box'),
            (5, 2, 'box'),
            (5, 3, 'box'),
            (5, 4, 'box'),
            (5, 5, 'box')
        ]
        n, k_side, mode = random.choice(configs)
        total = n * n

        # Trường hợp 1: Hai cạnh bên bằng k_side (x = k_side hoặc y = k_side), đáy b < 2 * k_side
        bases = [b for b in range(1, n + 1) if b < 2 * k_side]
        case1_pairs = []
        for b in bases:
            case1_pairs.append((k_side, b))
        for b in bases:
            if b != k_side:
                case1_pairs.append((b, k_side))
        n1 = len(case1_pairs)
        c1_str = '; '.join('(%s, %s)' % p for p in case1_pairs)
        bases_str = '; '.join(str(b) for b in bases)

        # Trường hợp 2: Hai cạnh bên bằng nhau và khác k_side (x = y != k_side), 2x > k_side
        side_vals = [x for x in range(1, n + 1) if x != k_side and 2 * x > k_side]
        case2_pairs = [(x, x) for x in side_vals]
        n2 = len(case2_pairs)
        c2_str = '; '.join('(%s, %s)' % p for p in case2_pairs)
        sides_str = '; '.join(str(x) for x in side_vals)

        n_fav = n1 + n2
        dec_val = (Decimal(n_fav) / Decimal(total)).normalize()
        kq_str = format(dec_val, 'f')
        if '.' in kq_str:
            kq_str = kq_str.rstrip('0').rstrip('.').replace('.', ',')

        if mode == 'dice':
            prompt_intro = (
                'Gieo đồng thời hai con xúc xắc cân đối, đồng chất I và II. Gọi $x, y$ lần lượt là số chấm xuất hiện trên con xúc xắc I và II. '
                'Tính xác suất để ba độ dài $x, y, %s$ lập thành độ dài ba cạnh của một tam giác cân.'
            ) % k_side
            omega_intro = 'Không gian mẫu $\\Omega$ gồm $6 \\cdot 6 = 36$ cặp số $(x, y)$ đồng khả năng với $x, y \\in \\{1; 2; 3; 4; 5; 6\\}$.'
        else:
            prompt_intro = (
                'Có hai hộp I và II, mỗi hộp chứa $5$ tấm thẻ cùng kích thước và khối lượng được đánh số $1; 2; 3; 4; 5$. '
                'Rút ngẫu nhiên từ mỗi hộp một tấm thẻ. Gọi $x, y$ lần lượt là số ghi trên tấm thẻ rút từ hộp I và hộp II. '
                'Tính xác suất để ba độ dài $x, y, %s$ lập thành độ dài ba cạnh của một tam giác cân.'
            ) % k_side
            omega_intro = 'Không gian mẫu $\\Omega$ gồm $5 \\cdot 5 = 25$ cặp số $(x, y)$ đồng khả năng với $x, y \\in \\{1; 2; 3; 4; 5\\}$.'

        noidungcauhoi = prompt_intro

        loigiai = (
            '%s\\\\\n'
            'Ba độ dài $x, y, %s$ lập thành độ dài ba cạnh của một tam giác cân trong hai trường hợp:\\\\\n'
            '- Trường hợp $1$: Hai cạnh bên bằng $%s$ (tức $x = %s$ hoặc $y = %s$). Để thỏa mãn bất đẳng thức tam giác thì cạnh đáy phải nhỏ hơn $%s + %s = %s$, suy ra cạnh đáy nhận các giá trị $%s$. Ta có $%s$ cặp là: $%s$.\\\\\n'
            '- Trường hợp $2$: Hai cạnh bên bằng nhau và khác $%s$ ($x = y \\neq %s$). Điều kiện tam giác là $x + x > %s$, suy ra $x \\in \\{%s\\}$. Ta có thêm $%s$ cặp là: $%s$.\\\\\n'
            'Tổng cộng có $%s + %s = %s$ kết quả thuận lợi.\\\\\n'
            'Vậy xác suất cần tìm là $P = \\dfrac{%s}{%s} = %s$.'
        ) % (
            omega_intro, k_side, k_side, k_side, k_side, k_side, k_side, 2 * k_side,
            bases_str, n1, c1_str, k_side, k_side, k_side, sides_str, n2, c2_str,
            n1, n2, n_fav, n_fav, total, kq_str
        )

        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
