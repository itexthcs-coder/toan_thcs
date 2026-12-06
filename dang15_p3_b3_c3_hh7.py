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

def bt_dang15_p3_b3_c3_hh7(self):
    # Dạng 15: Kết hợp tính chất vuông góc, song song và góc đối đỉnh
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        g_int = random.randint(28, 55)
        g_dec = Decimal(str(g_int)) + Decimal('0.5')
        kq = Decimal('90') - g_dec
        g_str = str(g_dec).replace('.', ',')
        kq_str = str(kq).replace('.', ',')

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (a1) at (0,2.8);\n'
            '\\coordinate (a2) at (6,2.8);\n'
            '\\coordinate (b1) at (0,0.5);\n'
            '\\coordinate (b2) at (6,0.5);\n'
            '\\coordinate (A) at (1.8,2.8);\n'
            '\\coordinate (B) at (1.8,0.5);\n'
            '\\coordinate (C) at (4.5,0.5);\n'
            '\\coordinate (c1) at (1.8,3.4);\n'
            '\\coordinate (c2) at (1.8,0);\n'
            '\\coordinate (d1) at (1.1,3.4);\n'
            '\\coordinate (d2) at (5.1,0);\n'
            '\\draw[line width=1pt] (a1)--(a2) (b1)--(b2) (c1)--(c2) (d1)--(d2);\n'
            '\\draw[line width=1pt] (1.8,2.6) -- (2.0,2.6) -- (2.0,2.8);\n'
            '\\fill (A) circle (1pt) node[above right] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below left] {$C$};\n'
            '\\node[above] at (0.3,2.8) {$a$};\n'
            '\\node[below] at (0.3,0.5) {$b$};\n'
            '\\node[left] at (1.8,3.3) {$c$};\n'
            '\\node[right] at (5.1,0.1) {$d$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho hai đường thẳng $a // b$. Đường thẳng $c$ vuông góc với $a$ tại $A$ và cắt $b$ tại $B$. '
            'Đường thẳng $d$ đi qua $A$ nằm trong góc vuông tạo bởi $c$ và $a$ sao cho góc nhọn tạo bởi $d$ và $c$ bằng $%s^\\circ$, '
            'đường thẳng $d$ cắt $b$ tại $C$. Tính số đo góc $\\widehat{ACB}$ (đơn vị: độ).\\\\'
            '%s'
            % (g_str, hinh_ve)
        )

        loigiai = (
            'Vì đường thẳng $c$ vuông góc với $a$ tại $A$ nên góc tạo bởi đường thẳng $c$ và đường thẳng $a$ bằng $90^\\circ$.\\\\'
            'Do đường thẳng $d$ đi qua $A$ và tạo với $c$ một góc nhọn bằng $%s^\\circ$ nên góc nhọn tạo bởi đường thẳng $d$ và đường thẳng $a$ bằng:\\\\'
            '$90^\\circ - %s^\\circ = %s^\\circ$.\\\\'
            'Vì $a // b$ nên góc $\\widehat{ACB}$ bằng góc nhọn tạo bởi đường thẳng $d$ và đường thẳng $a$ (hai góc so le trong).\\\\'
            'Vậy số đo góc $\\widehat{ACB}$ bằng $%s^\\circ$.'
            % (g_str, g_str, kq_str, kq_str)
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
