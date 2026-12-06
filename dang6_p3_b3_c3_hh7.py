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

def bt_dang6_p3_b3_c3_hh7(self):
    # Dạng 6: Giao điểm của hai tia phân giác của cặp góc trong cùng phía
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        g_nhon = random.randint(44, 76)
        if g_nhon % 2 != 0:
            g_nhon += 1
        g_tu = 180 - g_nhon
        nua_nhon = g_nhon // 2
        nua_tu = g_tu // 2
        kq = nua_nhon + nua_tu
        kq_str = str(kq)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (x) at (0,3);\n'
            '\\coordinate (x1) at (6,3);\n'
            '\\coordinate (y) at (0,0);\n'
            '\\coordinate (y1) at (6,0);\n'
            '\\coordinate (A) at (2.2,3);\n'
            '\\coordinate (B) at (1.5,0);\n'
            '\\coordinate (I) at (3.6,1.6);\n'
            '\\draw[line width=1pt] (x)--(x1) (y)--(y1) (A)--(B) (A)--(I)--(B);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (I) circle (1pt) node[right] {$I$};\n'
            '\\node[above] at (0.3,3) {$x$};\n'
            '\\node[above] at (5.7,3) {$x\x27$};\n'
            '\\node[below] at (0.3,0) {$y$};\n'
            '\\node[below] at (5.7,0) {$y\x27$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho hai đường thẳng $xx\x27 // yy\x27$. Đoạn thẳng $AB$ nối điểm $A \\in xx\x27$ và $B \\in yy\x27$ sao cho $\\widehat{x\x27AB} = %s^\\circ$. '
            'Kẻ tia phân giác của góc $\\widehat{x\x27AB}$ và tia phân giác của góc $\\widehat{y\x27BA}$, hai tia này cắt nhau tại $I$. '
            'Tính số đo góc $\\widehat{AIB}$ (đơn vị: độ).\\\\'
            '%s'
            % (g_tu, hinh_ve)
        )

        loigiai = (
            'Vì $xx\x27 // yy\x27$ nên góc đồng vị với góc kề bù của $\\widehat{x\x27AB}$ là $\\widehat{y\x27BA}$ có số đo bằng $180^\\circ - %s^\\circ = %s^\\circ$.\\\\'
            'Vì $AI$ là tia phân giác của $\\widehat{x\x27AB}$ nên $\\widehat{x\x27AI} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\'
            'Vì $BI$ là tia phân giác của $\\widehat{y\x27BA}$ nên $\\widehat{y\x27BI} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\'
            'Qua $I$, kẻ đường thẳng $Iz // xx\x27$ (tia $Iz$ nằm cùng phía với $Ax\x27$ bờ $AB$).\\\\'
            'Vì $Iz // xx\x27$ nên $\\widehat{zIA} = \\widehat{x\x27AI} = %s^\\circ$ (hai góc so le trong).\\\\'
            'Vì $xx\x27 // yy\x27$ và $Iz // xx\x27$ nên $Iz // yy\x27$, suy ra $\\widehat{zIB} = \\widehat{y\x27BI} = %s^\\circ$ (hai góc so le trong).\\\\'
            'Do đó $\\widehat{AIB} = \\widehat{zIA} + \\widehat{zIB} = %s^\\circ + %s^\\circ = %s^\\circ$.'
            % (g_tu, g_nhon, g_tu, nua_tu, g_nhon, nua_nhon, nua_tu, nua_nhon, nua_tu, nua_nhon, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
