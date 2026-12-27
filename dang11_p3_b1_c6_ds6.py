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

def bt_dang11_p3_b1_c6_ds6(self):
    # Dạng 11: Tìm số ô vuông cần tô thêm trên hình chữ nhật chia phần để biểu thị phân số p/q cho trước (TikZ)
    # 3 luoi co dinh:
    # Cfg 1: 3x4 = 12 o, to san 3 o, hoi to them de dat p/q trong {1/2 -> 6-3=3, 2/3 -> 8-3=5, 3/4 -> 9-3=6, 5/6 -> 10-3=7}
    # Cfg 2: 3x5 = 15 o, to san 4 o, hoi to them de dat p/q trong {2/5 -> 6-4=2, 3/5 -> 9-4=5, 2/3 -> 10-4=6, 4/5 -> 12-4=8}
    # Cfg 3: 4x5 = 20 o, to san 5 o, hoi to them de dat p/q trong {2/5 -> 8-5=3, 1/2 -> 10-5=5, 3/5 -> 12-5=7, 3/4 -> 15-5=10, 4/5 -> 16-5=11}
    cfgs = [
        (3, 4, [(0, 2), (1, 2), (0, 1)], [(1, 2), (2, 3), (3, 4), (5, 6)]),
        (3, 5, [(0, 2), (1, 2), (2, 2), (0, 1)], [(2, 5), (3, 5), (2, 3), (4, 5)]),
        (4, 5, [(0, 3), (1, 3), (2, 3), (0, 2), (1, 2)], [(2, 5), (1, 2), (3, 5), (3, 4), (4, 5)])
    ]
    rows, cols, shaded, targets = random.choice(cfgs)
    tot_cells = rows * cols
    cur_cells = len(shaded)
    p, q = random.choice(targets)
    need_cells = (tot_cells * p) // q
    add_cells = need_cells - cur_cells
    kq_str = str(add_cells)

    shaded_cmds = '\n'.join(['\\fill[black!28] (%s,%s) rectangle (%s,%s);' % (x, y, x + 1, y + 1) for x, y in shaded])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.62, font=\\footnotesize, line join=round, line cap=round]\n'
        '%s\n'
        '\\draw[step=1cm, line width=1pt] (0,0) grid (%s,%s);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (shaded_cmds, cols, rows)
    )

    noidungcauhoi = ('Cho hình chữ nhật được chia thành $%s$ ô vuông nhỏ bằng nhau, trong đó đã tô màu $%s$ ô vuông (như hình vẽ). Phải tô màu thêm ít nhất bao nhiêu ô vuông nhỏ nữa để phân số biểu thị tổng số ô đã tô màu so với cả hình chữ nhật bằng $\\dfrac{%s}{%s}$?\n%s' % (tot_cells, cur_cells, p, q, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = ('Quy đồng đưa phân số $\\dfrac{%s}{%s}$ về phân số có mẫu số bằng tổng số ô vuông $%s$:\\\\$\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s}$.\\\\Như vậy cần có tất cả $%s$ ô vuông được tô màu.\\\\Số ô vuông cần tô thêm là: $%s - %s = %s$ (ô).\\\\Vậy đáp án là $%s$.' % (p, q, tot_cells, p, q, p, tot_cells // q, q, tot_cells // q, need_cells, tot_cells, need_cells, need_cells, cur_cells, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
