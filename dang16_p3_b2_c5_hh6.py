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

def bt_dang16_p3_b2_c5_hh6(self):
    # Dạng 16: Bài toán thực tế lát gạch bông có họa tiết hình thoi và hình vuông đồng tâm đối xứng O (TikZ)
    a = random.choice([2, 3, 4])
    n = random.choice([8, 12, 16, 20, 24, 28, 32])
    area_one = Decimal(a * a) / Decimal(4)
    area_total = (n // 4) * a * a
    kq_str = str(area_total)

    def fmt(d):
        s = format(d.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1.1pt] (-1.5,-1.5) rectangle (1.5,1.5);\n'
        '\\draw[line width=1pt] (0,1.5)--(1.5,0)--(0,-1.5)--(-1.5,0)--cycle;\n'
        '\\fill[black!22] (-0.75,-0.75) rectangle (0.75,0.75);\n'
        '\\draw[line width=1pt] (-0.75,-0.75) rectangle (0.75,0.75);\n'
        '\\fill (0,0) circle (1.2pt) node[below left] {$O$};\n'
        '\\draw[<->, thin] (-1.5,1.8)--(1.5,1.8) node[midway, above] {$%s\\text{ dm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (a)
    )

    noidungcauhoi = (
        'Một loại gạch bông trang trí hình vuông cạnh $%s\\text{ dm}$ có tâm đối xứng $O$. Trên mỗi viên gạch, người ta nối trung điểm $4$ cạnh hình vuông để tạo một hình thoi ở giữa, rồi tiếp tục nối trung điểm $4$ cạnh của hình thoi để tô màu đậm hình vuông nhỏ ở trung tâm (như hình vẽ). Nếu lát $%s$ viên gạch loại này thì tổng diện tích phần họa tiết tô màu đậm bằng bao nhiêu đề-xi-mét vuông?\n%s'
        % (a, n, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Diện tích cả viên gạch hình vuông là: $%s^2 = %s\\text{ (dm}^2\\text{)}$.\\\\'
        'Hình thoi nối trung điểm $4$ cạnh có hai đường chéo đều bằng $%s\\text{ dm}$, nên diện tích bằng $\\dfrac{1}{2}$ diện tích viên gạch, tức $\\dfrac{%s}{2} = %s\\text{ dm}^2$.\\\\'
        'Hình vuông nhỏ tô màu đậm có hai đường chéo bằng cạnh của hình thoi và diện tích bằng $\\dfrac{1}{2}$ diện tích hình thoi, tức $\\dfrac{1}{4}$ diện tích viên gạch, bằng: $\\dfrac{%s}{4} = %s\\text{ (dm}^2\\text{)}$.\\\\'
        'Tổng diện tích phần họa tiết tô đậm trên $%s$ viên gạch là: $%s \\cdot %s = %s\\text{ (dm}^2\\text{)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (a, a * a, a, a * a, fmt(Decimal(a * a) / Decimal(2)), a * a, fmt(area_one), n, n, fmt(area_one), kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
