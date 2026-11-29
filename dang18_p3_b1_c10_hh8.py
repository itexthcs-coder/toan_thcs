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


def bt_dang18_p3_b1_c10_hh8(self):
    # Dạng 18: Bài toán thực tế tính chi phí giấy bìa sản xuất hộp quà hình chóp tam giác đều
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_pythagore = [(6, 8, 10), (5, 12, 13), (8, 15, 17), (7, 24, 25), (9, 12, 15), (12, 16, 20)]
        nua_a, d, b = random.choice(bo_pythagore)
        a = 2 * nua_a
        p = (3 * a) // 2
        sxq_1 = p * d
        gia_nghin = random.choice([10, 20, 30, 40, 50])
        chi_phi = (sxq_1 * gia_nghin) // 10
        kq_str = str(chi_phi)

        s_1_m2_str = str(Decimal(sxq_1) / Decimal('10000')).replace('.', ',')
        s_tong_m2_str = str(Decimal(sxq_1) / Decimal('10')).replace('.', ',').rstrip('0').rstrip(',')

        noidungcauhoi = (
            'Một xưởng sản xuất hộp quà giấy có dạng hình chóp tam giác đều không nắp (chỉ gồm $3$ mặt bên), '
            'độ dài cạnh đáy bằng $%s\\text{ cm}$, độ dài cạnh bên bằng $%s\\text{ cm}$ (mô phỏng như hình vẽ). '
            'Chi phí giấy bìa cứng để làm hộp là $%s\\,000\\text{ đồng/m}^2$. '
            'Nếu xưởng sản xuất $1\\,000$ chiếc hộp như vậy (coi diện tích mép dán không đáng kể) thì tiền mua giấy hết bao nhiêu nghìn đồng?\n'
            '\\begin{center}\n'
            '       \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '        \\coordinate (A) at (0,0);\n'
            '        \\coordinate (B) at (2.2,-1.4);\n'
            '        \\coordinate (C) at (5.2,0);\n'
            '        \\coordinate (H) at ($(A)!0.5!(B)$);\n'
            '        \\coordinate (M) at ($(B)!0.5!(C)$);\n'
            '        \\coordinate (O) at (intersection of C--H and A--M);\n'
            '        \\coordinate (S) at ($(O)+(0,3.8)$);\n'
            '        \\draw[line width=1pt] (S)--(A) (S)--(B) (S)--(C) (A)--(B)--(C) (S)--(H);\n'
            '        \\draw[line width=1pt, dashed] (A)--(C) (C)--(H) (S)--(O) (O)--(H);\n'
            '        \\fill (A) circle (1pt) node[left] {$A$};\n'
            '        \\fill (B) circle (1pt) node[below] {$B$};\n'
            '        \\fill (C) circle (1pt) node[right] {$C$};\n'
            '        \\fill (S) circle (1pt) node[above] {$S$};\n'
            '        \\fill (H) circle (1pt) node[below left] {$H$};\n'
            '        \\fill (O) circle (1pt) node[below right] {$O$};\n'
            '       \\end{tikzpicture}\n'
            '        \\end{center}'
            % (a, b, gia_nghin)
        )

        loigiai = (
            'Gọi $H$ là trung điểm cạnh đáy $AB$, khi đó $SH$ là trung đoạn của hình chóp tam giác đều và $HA = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\\\'
            'Áp dụng định lí Pythagore trong $\\Delta SHA$ vuông tại $H$, ta tính được trung đoạn:\\\\'
            '$d = SH = \\sqrt{%s^2 - %s^2} = \\sqrt{%s - %s} = %s\\text{ (cm)}$.\\\\'
            'Nửa chu vi mặt đáy của mỗi chiếc hộp là: $p = \\dfrac{3 \\cdot %s}{2} = %s\\text{ (cm)}$.\\\\'
            'Diện tích xung quanh (diện tích giấy làm $3$ mặt bên) của mỗi chiếc hộp là:\\\\'
            '$S_{xq} = p \\cdot d = %s \\cdot %s = %s\\text{ (cm}^2\\text{)} = %s\\text{ (m}^2\\text{)}$.\\\\'
            'Tổng diện tích giấy cần dùng để sản xuất $1\\,000$ chiếc hộp là:\\\\'
            '$S_{\\text{tổng}} = 1\\,000 \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\'
            'Số tiền mua giấy bìa hết là: $%s \\cdot %s = %s$ (nghìn đồng).'
            % (a, nua_a, b, nua_a, b**2, nua_a**2, d, a, p, p, d, sxq_1, s_1_m2_str, s_1_m2_str, s_tong_m2_str, s_tong_m2_str, gia_nghin, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
