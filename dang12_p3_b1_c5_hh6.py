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

def bt_dang12_p3_b1_c5_hh6(self):
    # Dạng 12: Tìm cạnh hình vuông nhỏ cắt ở 4 góc hình vuông lớn giữ nguyên 4 trục đối xứng (TikZ)
    x = random.choice([2, 3, 4, 5])
    a = 2 * x + random.choice([3, 4, 5, 6])
    s_lon = a * a
    s_cat = 4 * x * x
    s_con = s_lon - s_cat
    kq_str = str(x)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=0.8pt, dashed] (-1.8,-1.8) rectangle (1.8,1.8);\n'
        '\\fill[black!15] (-1.0,1.8)--(1.0,1.8)--(1.0,1.0)--(1.8,1.0)--(1.8,-1.0)--(1.0,-1.0)--(1.0,-1.8)--(-1.0,-1.8)--(-1.0,-1.0)--(-1.8,-1.0)--(-1.8,1.0)--(-1.0,1.0)--cycle;\n'
        '\\draw[line width=1.1pt] (-1.0,1.8)--(1.0,1.8)--(1.0,1.0)--(1.8,1.0)--(1.8,-1.0)--(1.0,-1.0)--(1.0,-1.8)--(-1.0,-1.8)--(-1.0,-1.0)--(-1.8,-1.0)--(-1.8,1.0)--(-1.0,1.0)--cycle;\n'
        '\\node[above] at (-1.4,1.8) {$x$};\n'
        '\\node[left] at (-1.8,1.4) {$x$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Từ một tấm bìa hình vuông có cạnh bằng $%s\\text{ cm}$, người ta cắt bỏ đi ở bốn góc bốn hình vuông nhỏ bằng nhau cùng có cạnh là $x\\text{ cm}$ ($2x < %s$) để phần còn lại là hình chữ thập (tô xám như hình vẽ) giữ nguyên được cả $4$ trục đối xứng của hình vuông ban đầu. Biết diện tích phần hình chữ thập còn lại bằng $%s\\text{ cm}^2$. Giá trị của $x$ bằng bao nhiêu?\n%s'
        % (a, a, s_con, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Diện tích hình vuông ban đầu là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Tổng diện tích $4$ hình vuông nhỏ bị cắt ở bốn góc là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Diện tích của mỗi hình vuông nhỏ bị cắt là: $%s : 4 = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Vì $x^2 = %s = %s^2$ (với $x > 0$) nên $x = %s$.\\\\'
        'Vậy đáp án là $%s$.'
        % (a, a, s_lon, s_lon, s_con, s_cat, s_cat, x * x, x * x, x, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
