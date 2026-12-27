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

def bt_dang8_p3_b2_c5_hh6(self):
    # Dạng 8: Ghép 4 hình chữ nhật bằng nhau quanh tâm O tạo hình vuông ngoài và ô vuông trống ở giữa (TikZ)
    L = random.choice([10, 11, 12, 13, 14, 15, 16])
    b = random.choice([2, 3, 4])
    while 2 * b >= L - 1:
        b = 2
    a = L - b
    inner_side = a - b  # = L - 2b
    inner_area = inner_side * inner_side
    kq_str = str(inner_area)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\fill[black!18] (-1.7,0.7) rectangle (0.7,1.7);\n'
        '\\fill[black!18] (0.7,-0.7) rectangle (1.7,1.7);\n'
        '\\fill[black!18] (-0.7,-1.7) rectangle (1.7,-0.7);\n'
        '\\fill[black!18] (-1.7,-1.7) rectangle (-0.7,0.7);\n'
        '\\draw[line width=1pt] (-1.7,-1.7) rectangle (1.7,1.7);\n'
        '\\draw[line width=1pt] (-0.7,-0.7) rectangle (0.7,0.7);\n'
        '\\draw[line width=1pt] (-0.7,0.7)--(-1.7,0.7) (0.7,0.7)--(0.7,1.7) (0.7,-0.7)--(1.7,-0.7) (-0.7,-0.7)--(-0.7,-1.7);\n'
        '\\fill (0,0) circle (1.3pt) node[below left] {$O$};\n'
        '\\draw[<->, thin] (-1.7,2.0)--(1.7,2.0) node[midway, above] {$%s\\text{ cm}$};\n'
        '\\draw[<->, thin] (2.0,-1.7)--(2.0,-0.7) node[midway, right] {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (L, b)
    )

    noidungcauhoi = (
        'Ghép $4$ hình chữ nhật tô màu bằng nhau xoay đều quanh tâm đối xứng $O$ để tạo thành một hình vuông lớn có cạnh dài $%s\\text{ cm}$ và để trống một hình vuông nhỏ nhận $O$ làm tâm ở chính giữa (như hình vẽ). Biết chiều rộng mỗi hình chữ nhật bằng $%s\\text{ cm}$. Diện tích của hình vuông nhỏ ở chính giữa bằng bao nhiêu xăng-ti-mét vuông?\n%s'
        % (L, b, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Mỗi cạnh của hình vuông lớn gồm chiều dài $a$ và chiều rộng $b = %s\\text{ cm}$ của các hình chữ nhật ghép lại, nên chiều dài mỗi hình chữ nhật là:\\\\'
        '$a = %s - %s = %s\\text{ (cm)}$.\\\\'
        'Cạnh của hình vuông nhỏ ở chính giữa bằng hiệu giữa chiều dài và chiều rộng của mỗi hình chữ nhật:\\\\'
        '$%s - %s = %s\\text{ (cm)}$.\\\\'
        'Vậy diện tích hình vuông nhỏ ở chính giữa là: $%s^2 = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (b, L, b, a, a, b, inner_side, inner_side, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
