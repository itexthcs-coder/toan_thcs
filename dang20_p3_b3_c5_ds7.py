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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
        return str(int(val))
    s = str(round(float(val), 4))
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang20_p3_b3_c5_ds7(self):
    # Dạng 20: Bài toán Tiêu thụ năng lượng — Tính chênh lệch tiền điện giữa hai tháng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            e_min = randint(140, 175)
            e_max = randint(215, 265)
            e_mid1 = randint(e_min + 10, e_max - 10)
            e_mid2 = randint(e_min + 10, e_max - 10)
            don_gia = random.choice([2.0, 2.2, 2.4, 2.5, 2.8, 3.0])
            chenh_dien = e_max - e_min
            chenh_tien = round(chenh_dien * don_gia, 2)
            kq_str = fmt_num(chenh_tien)
            if e_mid1 != e_mid2 and len(kq_str) <= 4:
                break
        
        dg_s = fmt_num(don_gia)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (5.5,0) node[below] {Tháng};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,3.5) node[above] {Điện năng (kWh)};\n'
            '\\draw[line width=1pt] (1,0) -- (1,-0.08) node[below] {$1$};\n'
            '\\draw[line width=1pt] (2.2,0) -- (2.2,-0.08) node[below] {$2$};\n'
            '\\draw[line width=1pt] (3.4,0) -- (3.4,-0.08) node[below] {$3$};\n'
            '\\draw[line width=1pt] (4.6,0) -- (4.6,-0.08) node[below] {$4$};\n'
            '\\draw[line width=1pt] (1,1.6) -- (2.2,0.8) -- (3.4,2.2) -- (4.6,3.0);\n'
            '\\fill (1,1.6) circle (1pt) node[above] {$%s$};\n'
            '\\fill (2.2,0.8) circle (1pt) node[below] {$%s$};\n'
            '\\fill (3.4,2.2) circle (1pt) node[above] {$%s$};\n'
            '\\fill (4.6,3.0) circle (1pt) node[above] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (e_mid1, e_min, e_mid2, e_max)
        )
        
        noidungcauhoi = (
            'Biểu đồ đoạn thẳng dưới đây biểu diễn lượng điện năng tiêu thụ của một hộ gia đình trong $4$ tháng đầu năm (đơn vị: $\\text{kWh}$):\n%s\n'
            'Biết đơn giá điện bình quân là $%s$ nghìn đồng/$\\text{kWh}$. Trong tháng tiêu thụ nhiều điện nhất, gia đình đó phải trả nhiều hơn tháng tiêu thụ ít điện nhất bao nhiêu nghìn đồng?'
            % (tikz, dg_s)
        )
        dapan = '\\shortans[0]{$%s$}\n' % kq_str
        loigiai = (
            'Quan sát biểu đồ đoạn thẳng, ta thấy:\\\\ '
            '- Tháng tiêu thụ nhiều điện nhất là tháng $4$ với $%s\\text{ kWh}$.\\\\ '
            '- Tháng tiêu thụ ít điện nhất là tháng $2$ với $%s\\text{ kWh}$.\\\\ '
            'Lượng điện năng tiêu thụ chênh lệch giữa hai tháng này là:\\\\ '
            '$%s - %s = %s$ ($\\text{kWh}$).\\\\ '
            'Số tiền điện gia đình đó phải trả nhiều hơn là:\\\\ '
            '$%s \\cdot %s = %s$ (nghìn đồng).'
            % (e_max, e_min, e_max, e_min, chenh_dien, chenh_dien, dg_s, kq_str)
        )
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
