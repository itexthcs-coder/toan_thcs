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

def bt_dang4_p3_b3_c5_ds7(self):
    # Dạng 4: Xác định thời điểm giao nhau của hai đường gấp khúc trên biểu đồ kép
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        nam_dau = randint(2018, 2021)
        so_nam = random.choice([4, 6])
        nam_cuoi = nam_dau + so_nam
        k_giao = randint(1, so_nam - 1)
        nam_giao = nam_dau + k_giao
        
        v_M = randint(2, 5)
        v_N = randint(1, 4)
        val_giao = randint(24, 42)
        
        m1 = val_giao - k_giao * v_M
        m2 = val_giao + (so_nam - k_giao) * v_M
        n1 = val_giao + k_giao * v_N
        n2 = val_giao - (so_nam - k_giao) * v_N
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (5.5,0) node[below] {Năm};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,3.6) node[above] {Giá trị};\n'
            '\\draw[line width=1pt] (1,0) -- (1,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (4.5,0) -- (4.5,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (1,1.0) -- (4.5,3.0);\n'
            '\\draw[line width=1pt, dashed] (1,2.8) -- (4.5,1.2);\n'
            '\\fill (1,1.0) circle (1pt) node[left] {$%s$};\n'
            '\\fill (4.5,3.0) circle (1pt) node[right] {$%s$ ($M$)};\n'
            '\\fill (1,2.8) circle (1pt) node[left] {$%s$};\n'
            '\\fill (4.5,1.2) circle (1pt) node[right] {$%s$ ($N$)};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (nam_dau, nam_cuoi, m1, m2, n1, n2)
        )
        
        kq_str = fmt_num(nam_giao)
        noidungcauhoi = (
            'Biểu đồ đoạn thẳng kép dưới đây biểu diễn hai đại lượng $M$ (nét liền) và $N$ (nét đứt) trong giai đoạn từ năm $%s$ đến năm $%s$. Năm $%s$, $M = %s$ và $N = %s$. Đến năm $%s$, $M = %s$ và $N = %s$.\n%s\n'
            'Coi đồ thị của mỗi đại lượng trong giai đoạn này là một đoạn thẳng. Hai đoạn thẳng biểu diễn $M$ và $N$ cắt nhau tại thời điểm ứng với năm nào?'
            % (nam_dau, nam_cuoi, nam_dau, m1, n1, nam_cuoi, m2, n2, tikz)
        )
        dapan = '\\shortans[0]{$%s$}\n' % kq_str
        loigiai = (
            'Trong giai đoạn từ năm $%s$ đến năm $%s$ (kéo dài $%s - %s = %s$ năm):\\\\ '
            '- Mỗi năm đại lượng $M$ tăng thêm: $\\dfrac{%s - %s}{%s} = %s$ (đơn vị).\\\\ '
            '- Mỗi năm đại lượng $N$ giảm đi: $\\dfrac{%s - %s}{%s} = %s$ (đơn vị).\\\\ '
            'Ban đầu ở năm $%s$, đại lượng $N$ lớn hơn đại lượng $M$ là: $%s - %s = %s$ (đơn vị).\\\\ '
            'Sau mỗi năm, khoảng cách giữa $N$ và $M$ thu hẹp lại: $%s + %s = %s$ (đơn vị).\\\\ '
            'Thời gian để hai đại lượng bằng nhau (hai đoạn thẳng cắt nhau) kể từ năm $%s$ là:\\\\ '
            '$\\dfrac{%s}{%s} = %s$ (năm).\\\\ '
            'Vậy hai đoạn thẳng cắt nhau vào năm $%s + %s = %s$.'
            % (nam_dau, nam_cuoi, nam_cuoi, nam_dau, so_nam,
               m2, m1, so_nam, v_M,
               n1, n2, so_nam, v_N,
               nam_dau, n1, m1, n1 - m1,
               v_M, v_N, v_M + v_N,
               nam_dau, n1 - m1, v_M + v_N, k_giao,
               nam_dau, k_giao, nam_giao)
        )
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
