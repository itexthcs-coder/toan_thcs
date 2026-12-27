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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D

def bt_dang14_p1_b2_c5_hh6(self):
    # Dạng 14: Tìm điểm chồng khít với điểm A khi quay nửa vòng quanh tâm đối xứng O trên lưới ô vuông (TikZ)
    cfg = random.choice(['c1', 'c2', 'c3', 'c4'])
    pts = ['B', 'C', 'D', 'E']
    random.shuffle(pts)
    p_true, p_f1, p_f2, p_f3 = pts[0], pts[1], pts[2], pts[3]

    grid = '\\draw[step=0.5cm, black!25, very thin] (0,0) grid (4.0,3.0);\n'
    # Tam O tai (2.0, 1.5)
    o_pt = (2.0, 1.5)
    if cfg == 'c1':
        a_pt = (1.0, 2.5)   # lech (-2, +2) o -> doi xung (+2, -2) o = (3.0, 0.5)
        t_pt = (3.0, 0.5)
        f_pts = [(3.0, 2.5), (1.0, 0.5), (2.5, 0.5)]
        mota = 'Từ điểm $A$ đi sang phải $2$ ô và xuống dưới $2$ ô thì đến tâm $O$; tiếp tục đi sang phải $2$ ô và xuống dưới $2$ ô nữa sẽ đến điểm $%s$. Vậy khi quay nửa vòng quanh $O$, điểm $A$ chồng khít lên điểm $%s$.' % (p_true, p_true)
    elif cfg == 'c2':
        a_pt = (0.5, 2.0)   # lech (-3, +1) o -> doi xung (+3, -1) o = (3.5, 1.0)
        t_pt = (3.5, 1.0)
        f_pts = [(3.5, 2.0), (0.5, 1.0), (3.0, 1.0)]
        mota = 'Điểm $A$ nằm bên trái $O$ là $3$ ô và phía trên $O$ là $1$ ô. Khi quay nửa vòng quanh $O$, điểm chồng khít với $A$ phải nằm bên phải $O$ là $3$ ô và phía dưới $O$ là $1$ ô, đó là điểm $%s$.' % (p_true)
    elif cfg == 'c3':
        a_pt = (3.0, 2.5)   # (+2, +2) -> (-2, -2) = (1.0, 0.5)
        t_pt = (1.0, 0.5)
        f_pts = [(1.0, 2.5), (3.0, 0.5), (1.5, 0.5)]
        mota = 'Điểm $A$ cách $O$ sang phải $2$ ô và lên trên $2$ ô, nên điểm đối xứng qua $O$ với $A$ phải cách $O$ sang trái $2$ ô và xuống dưới $2$ ô, đó là điểm $%s$.' % (p_true)
    else:
        a_pt = (1.5, 0.5)   # (-1, -2) -> (+1, +2) = (2.5, 2.5)
        t_pt = (2.5, 2.5)
        f_pts = [(2.5, 0.5), (1.5, 2.5), (3.0, 2.5)]
        mota = 'Điểm $A$ cách $O$ sang trái $1$ ô và xuống dưới $2$ ô, nên điểm đối xứng với $A$ qua tâm $O$ cách $O$ sang phải $1$ ô và lên trên $2$ ô, đó là điểm $%s$.' % (p_true)

    pt_draw = (
        '\\fill (%s,%s) circle (1.6pt) node[below right] {$O$};\n'
        '\\fill (%s,%s) circle (1.6pt) node[above left] {$A$};\n'
        '\\fill (%s,%s) circle (1.6pt) node[below right] {$%s$};\n'
        '\\fill (%s,%s) circle (1.6pt) node[above right] {$%s$};\n'
        '\\fill (%s,%s) circle (1.6pt) node[below left] {$%s$};\n'
        '\\fill (%s,%s) circle (1.6pt) node[right] {$%s$};\n'
        % (
            o_pt[0], o_pt[1],
            a_pt[0], a_pt[1],
            t_pt[0], t_pt[1], p_true,
            f_pts[0][0], f_pts[0][1], p_f1,
            f_pts[1][0], f_pts[1][1], p_f2,
            f_pts[2][0], f_pts[2][1], p_f3
        )
    )
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        + grid + pt_draw +
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Trên lưới ô vuông dưới đây, cho điểm $O$, điểm $A$ và bốn điểm $B, C, D, E$. Khi quay mặt phẳng một nửa vòng ($180^\\circ$) xung quanh điểm $O$, điểm $A$ sẽ chồng khít lên điểm nào?\n%s'
        % (tikz)
    )
    da = 'Điểm $%s$' % (p_true)
    das1, das2, das3 = 'Điểm $%s$' % (p_f1), 'Điểm $%s$' % (p_f2), 'Điểm $%s$' % (p_f3)

    list_1 = ['\\True ' + str(da), str(das1), str(das2), str(das3)]
    random.shuffle(list_1)

    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\choice \n' +
        '{' + str(list_1[0]) + '}\n' +
        '{' + str(list_1[1]) + '}\n' +
        '{' + str(list_1[2]) + '}\n' +
        '{' + str(list_1[3]) + '}\n' +
        '\\loigiai{' + str(mota) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
