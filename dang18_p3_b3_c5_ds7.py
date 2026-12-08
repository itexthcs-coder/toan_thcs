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

def bt_dang18_p3_b3_c5_ds7(self):
    # Dạng 18: Bài toán Chuyển động — Tính vận tốc trung bình từ đồ thị quãng đường
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            t1 = random.choice([1.0, 1.5, 2.0])
            t2 = t1 + random.choice([0.5, 1.0])
            t3 = random.choice([4, 5])
            if t3 > t2 + 0.5:
                s1 = randint(18, 30)
                v_tb = random.choice([11.5, 12.5, 13.5, 14.5, 15.5, 16.5])
                s_tong = t3 * v_tb
                kq_str = fmt_num(v_tb)
                if s_tong == int(s_tong) and int(s_tong) > s1 + 10 and len(kq_str) <= 4:
                    s_tong = int(s_tong)
                    break
        
        t1_s, t2_s = fmt_num(t1), fmt_num(t2)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (5.5,0) node[below] {Thời gian (giờ)};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,3.5) node[above] {Quãng đường (km)};\n'
            '\\draw[line width=1pt] (1.6,0) -- (1.6,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (2.8,0) -- (2.8,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (4.5,0) -- (4.5,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (0,0) -- (1.6,1.4) -- (2.8,1.4) -- (4.5,3.0);\n'
            '\\fill (0,0) circle (1pt) node[below left] {$0$};\n'
            '\\fill (1.6,1.4) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (2.8,1.4) circle (1pt) node[above] {$%s$};\n'
            '\\fill (4.5,3.0) circle (1pt) node[above] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (t1_s, t2_s, t3, s1, s1, s_tong)
        )
        
        noidungcauhoi = (
            'Biểu đồ đoạn thẳng dưới đây biểu diễn quãng đường đi được của một người đi xe đạp theo thời gian: xuất phát lúc $0\\text{ giờ}$ tại mốc $0\\text{ km}$; sau $%s\\text{ giờ}$ đi được $%s\\text{ km}$; sau $%s\\text{ giờ}$ vẫn ở mốc $%s\\text{ km}$ (nghỉ giải lao); sau $%s\\text{ giờ}$ đi được $%s\\text{ km}$.\n%s\n'
            'Tính vận tốc trung bình của người đó trên cả hành trình $%s\\text{ giờ}$ (đơn vị: $\\text{km/h}$).'
            % (t1_s, s1, t2_s, s1, t3, s_tong, tikz, t3)
        )
        dapan = '\\shortans[0]{$%s$}\n' % kq_str
        loigiai = (
            'Quan sát biểu đồ đoạn thẳng, tổng quãng đường người đi xe đạp đi được là $%s\\text{ km}$ trong tổng thời gian là $%s\\text{ giờ}$ (kể cả thời gian nghỉ giải lao).\\\\ '
            'Vận tốc trung bình của người đó trên cả hành trình là:\\\\ '
            '$\\dfrac{%s}{%s} = %s$ ($\\text{km/h}$).'
            % (s_tong, t3, s_tong, t3, kq_str)
        )
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
