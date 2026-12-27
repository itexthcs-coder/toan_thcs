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

def bt_dang14_p3_b2_c5_hh6(self):
    # Dạng 14: Hình chữ thập ghép bởi hai hình chữ nhật vuông góc quanh tâm đối xứng O (TikZ)
    a = random.choice([8, 10, 12, 14, 15, 16, 18, 20])
    b = random.choice([2, 3, 4, 5])
    while b >= a - 2:
        b = 2
    perim = 4 * a
    area = 2 * a * b - b * b
    kq_str = str(area)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\fill[black!15] (-2.0,-0.55) rectangle (2.0,0.55);\n'
        '\\fill[black!15] (-0.55,-2.0) rectangle (0.55,2.0);\n'
        '\\draw[line width=1pt] (-0.55,2.0)--(0.55,2.0)--(0.55,0.55)--(2.0,0.55)--(2.0,-0.55)--(0.55,-0.55)--(0.55,-2.0)--(-0.55,-2.0)--(-0.55,-0.55)--(-2.0,-0.55)--(-2.0,0.55)--(-0.55,0.55)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (-0.55,-0.55) rectangle (0.55,0.55);\n'
        '\\fill (0,0) circle (1.3pt) node[above right=1pt] {$O$};\n'
        '\\draw[<->, thin] (-2.0,-2.35)--(2.0,-2.35) node[midway, below] {$a$};\n'
        '\\draw[<->, thin] (2.3,-0.55)--(2.3,0.55) node[midway, right] {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (b)
    )

    noidungcauhoi = (
        'Ghép hai thanh hình chữ nhật giống nhau có kích thước $a\\text{ cm} \\times %s\\text{ cm}$ đặt vuông góc và chồng lên nhau tại phần vuông chính giữa nhận tâm $O$ làm tâm đối xứng (như hình vẽ). Biết chu vi đường viền ngoài của hình dấu cộng thu được bằng $%s\\text{ cm}$. Diện tích của hình dấu cộng đó bằng bao nhiêu xăng-ti-mét vuông?\n%s'
        % (b, perim, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    arm = Decimal(a - b) / Decimal(2)
    def fmt(d):
        s = format(d.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    loigiai = (
        'Nhờ tính đối xứng quanh tâm $O$, hình dấu cộng có $4$ đầu cánh rộng $%s\\text{ cm}$ và $8$ cạnh nhô ra ở $4$ nhánh đều dài bằng nhau là $\\dfrac{a - %s}{2}\\text{ cm}$.\\\\'
        'Do đó chu vi đường viền ngoài bằng $4 \\cdot %s + 8 \\cdot \\dfrac{a - %s}{2} = 4a$.\\\\'
        'Suy ra $a = \\dfrac{%s}{4} = %s\\text{ (cm)}$ (mỗi nhánh nhô ra dài $%s\\text{ cm}$).\\\\'
        'Diện tích hình dấu cộng bằng tổng diện tích hai hình chữ nhật trừ đi diện tích phần hình vuông cạnh $%s\\text{ cm}$ bị chồng lên nhau ở giữa:\\\\'
        '$S = 2 \\cdot %s \\cdot %s - %s^2 = %s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (b, b, b, b, perim, a, fmt(arm), b, a, b, b, 2 * a * b, b * b, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
