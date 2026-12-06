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

def bt_dang8_p3_b3_c3_hh7(self):
    # Dạng 8: Vận dụng tính chất bắc cầu của ba đường thẳng song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        g_nhon = random.randint(38, 64)
        kq = 180 - g_nhon
        kq_str = str(kq)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (a1) at (0,3);\n'
            '\\coordinate (a2) at (6,3);\n'
            '\\coordinate (b1) at (0,1.7);\n'
            '\\coordinate (b2) at (6,1.7);\n'
            '\\coordinate (c1) at (0,0.4);\n'
            '\\coordinate (c2) at (6,0.4);\n'
            '\\coordinate (d1) at (1.6,0);\n'
            '\\coordinate (d2) at (4.4,3.5);\n'
            '\\coordinate (A) at (intersection of a1--a2 and d1--d2);\n'
            '\\coordinate (B) at (intersection of b1--b2 and d1--d2);\n'
            '\\coordinate (C) at (intersection of c1--c2 and d1--d2);\n'
            '\\draw[line width=1pt] (a1)--(a2) (b1)--(b2) (c1)--(c2) (d1)--(d2);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[above left] {$C$};\n'
            '\\node[above] at (0.3,3) {$a$};\n'
            '\\node[above] at (0.3,1.7) {$b$};\n'
            '\\node[above] at (0.3,0.4) {$c$};\n'
            '\\node[right] at (4.4,3.4) {$d$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho ba đường thẳng phân biệt $a, b, c$ sao cho $a // b$ và $b // c$. '
            'Một đường thẳng $d$ cắt $a, b, c$ lần lượt tại $A, B, C$. '
            'Biết một góc nhọn tạo bởi đường thẳng $d$ và đường thẳng $a$ có số đo bằng $%s^\\circ$, '
            'tính số đo góc tù tạo bởi đường thẳng $d$ và đường thẳng $c$ (đơn vị: độ).\\\\'
            '%s'
            % (g_nhon, hinh_ve)
        )

        loigiai = (
            'Vì ba đường thẳng $a, b, c$ phân biệt có $a // b$ và $b // c$ nên theo tính chất bắc cầu ta suy ra $a // c$.\\\\'
            'Đường thẳng $d$ cắt hai đường thẳng song song $a$ và $c$ lần lượt tại $A$ và $C$ nên góc nhọn tạo bởi $d$ và $c$ tại đỉnh $C$ bằng góc nhọn tạo bởi $d$ và $a$ tại đỉnh $A$ (hai góc đồng vị) và bằng $%s^\\circ$.\\\\'
            'Vì góc tù và góc nhọn cùng đỉnh $C$ tạo bởi đường thẳng $d$ và đường thẳng $c$ là hai góc kề bù nên số đo góc tù cần tìm là:\\\\'
            '$180^\\circ - %s^\\circ = %s^\\circ$.\\\\'
            'Vậy số đo góc tù tạo bởi $d$ và $c$ bằng $%s^\\circ$.'
            % (g_nhon, g_nhon, kq_str, kq_str)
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
