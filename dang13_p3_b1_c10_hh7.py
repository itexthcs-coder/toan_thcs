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

def bt_dang13_p3_b1_c10_hh7(self):
    b = random.randint(3, 6)
    a = random.randint(b + 2, b + 6)
    c = random.randint(4, 9)
    L = 2 * (a + b)
    D = 2 * b + c
    V = a * b * c

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.62, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,1.6)--(7.2,1.6)--(7.2,3.4)--(0,3.4)--cycle;\n'
        '\\draw[line width=1pt] (1.4,0)--(3.6,0)--(3.6,5.0)--(1.4,5.0)--cycle;\n'
        '\\draw[line width=1pt] (5.0,1.6)--(5.0,3.4);\n'
        '\\node[below] at (0.7,1.6) {$%s\\text{ cm}$};\n'
        '\\draw[<->] (0,3.8)--(7.2,3.8) node[midway, above] {$L = %s\\text{ cm}$};\n'
        '\\draw[<->] (7.8,0)--(7.8,5.0) node[midway, right] {$D = %s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(b), str(L), str(D))

    noidungcauhoi = (
        '''Cho hình khai triển của một hình hộp chữ nhật như hình vẽ. Biết chiều rộng mặt đáy là $%s\\text{ cm}$, tổng chiều dài dải bốn mặt bên là $L = %s\\text{ cm}$ và tổng chiều cao ba hình chữ nhật xếp dọc là $D = %s\\text{ cm}$.
%s
Khi gấp lại thành hình hộp chữ nhật, thể tích của hình hộp chữ nhật đó bằng bao nhiêu $\\text{cm}^3$?'''
        % (str(b), str(L), str(D), tikz_code)
    )
    dapan = '\\shortans[0]{$%s$}\n' % str(V)
    loigiai = (
        '''Tổng chiều dài dải bốn mặt bên chính là chu vi đáy $L = 2(a + b) = %s\\text{ cm}$, suy ra $a + b = \\dfrac{%s}{2} = %s\\text{ cm}$.\\\\
Do đó chiều dài mặt đáy là $a = %s - %s = %s\\text{ cm}$.\\\\
Mặt đáy có chiều rộng là $b = %s\\text{ cm}$, nên tổng chiều cao ba hình xếp dọc là $D = b + c + b = 2b + c = %s\\text{ cm}$.\\\\
Suy ra chiều cao hình hộp chữ nhật là $c = %s - 2 \\cdot %s = %s\\text{ cm}$.\\\\
Vậy thể tích của hình hộp chữ nhật là $V = %s \\cdot %s \\cdot %s = %s\\text{ cm}^3$.'''
        % (str(L), str(L), str(a + b), str(a + b), str(b), str(a), str(b), str(D), str(D), str(b), str(c), str(a), str(b), str(c), str(V))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
