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



def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang18_p3_b1_c10_hh7(self):
    a = random.choice([4.0, 4.5, 5.0, 5.5, 6.0])
    b = 2.0
    c = 2.0
    nx = int(round(a / 0.5))
    ny = 4
    nz = 4
    tot = nx * ny * nz
    a_s = fmt_num(a)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.78, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.6,0);\n'
        '\\coordinate (D) at (5.6,1.0);\n'
        '\\coordinate (A) at (1.0,1.0);\n'
        '\\coordinate (B1) at (0,2.2);\n'
        '\\coordinate (C1) at (4.6,2.2);\n'
        '\\coordinate (D1) at (5.6,3.2);\n'
        '\\coordinate (A1) at (1.0,3.2);\n'
        '\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(A1)--(B1)--cycle (B1)--(C1)--(D1) (C)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1);\n'
        '\\node[below] at (2.3,0) {$%s\\text{ m}$};\n'
        '\\node[below right] at (5.1,0.5) {$2\\text{ m}$};\n'
        '\\node[right] at (5.6,2.1) {$2\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % a_s

    noidungcauhoi = (
        '''Một xe đông lạnh có lòng thùng hàng dạng hình hộp chữ nhật dài $%s\\text{ m}$, rộng $2\\text{ m}$ và cao $2\\text{ m}$ (như hình vẽ).
%s
Người ta xếp khít vào thùng xe các kiện hàng hình lập phương cạnh $0,5\\text{ m}$. Thùng xe đó xếp được tối đa bao nhiêu kiện hàng?'''
        % (a_s, tikz_code)
    )
    dapan = '\\shortans[0]{$%s$}\n' % str(tot)
    loigiai = (
        '''Theo chiều dài $%s\\text{ m}$ xếp được $\\dfrac{%s}{0,5} = %s$ kiện hàng.\\\\
Theo chiều rộng $2\\text{ m}$ xếp được $\\dfrac{2}{0,5} = 4$ kiện hàng, theo chiều cao $2\\text{ m}$ xếp được $4$ lớp.\\\\
Vậy số kiện hàng xếp được tối đa là $%s \\cdot 4 \\cdot 4 = %s$ (kiện hàng).'''
        % (a_s, a_s, str(nx), str(nx), str(tot))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
