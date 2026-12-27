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

def bt_dang3_p3_b1_c5_hh6(self):
    # Dạng 3: Tìm chu vi đa giác đối xứng khi gấp đôi tờ bìa chữ nhật và cắt góc (TikZ)
    b = random.choice([10, 12, 14, 16])
    c_1, c_2, e = random.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13)])
    a = c_1 + random.choice([2, 3, 4])
    while b <= c_2 + 1:
        b += 4
    # Cat goc phai-tren o mep ngoai, giu phan con lai:
    # Nua to giay rong a, cao b. Cat tam giac vuong canh c_1 (tren), c_2 (phai), canh huyen e.
    # Khi mo ra doi xung qua nep gap ben trai:
    # Canh tren con lai: 2*(a - c_1); 2 canh cheo: 2*e; 2 canh dung: 2*(b - c_2); canh day: 2*a.
    cv = 2 * (a - c_1) + 2 * e + 2 * (b - c_2) + 2 * a
    kq_str = str(cv)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=0.8pt, black!35, dashed] (0,2.8)--(2.0,2.8)--(2.0,0);\n'
        '\\draw[line width=1.1pt] (0,0)--(2.0,0)--(2.0,1.6)--(1.1,2.8)--(0,2.8);\n'
        '\\draw[line width=1pt, dashed] (0,-0.3)--(0,3.1) node[above] {Nếp gấp};\n'
        '\\node[above] at (1.55,2.8) {$%s$};\n'
        '\\node[right] at (2.0,2.2) {$%s$};\n'
        '\\node[below left] at (1.6,2.2) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (c_1, c_2, e)
    )

    noidungcauhoi = (
        'Gấp đôi một tờ giấy hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ theo trục đối xứng thẳng đứng để được mảnh giấy hai lớp rộng $%s\\text{ cm}$, cao $%s\\text{ cm}$. Cắt bỏ ở góc trên bên phải một tam giác vuông có hai cạnh góc vuông dài $%s\\text{ cm}$, $%s\\text{ cm}$ và cạnh huyền dài $%s\\text{ cm}$ (như hình vẽ). Khi mở phần giấy còn lại ra, ta được một hình lục giác có trục đối xứng. Chu vi của hình lục giác thu được bằng bao nhiêu xăng-ti-mét?\n%s'
        % (2 * a, b, a, b, c_1, c_2, e, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Trên nửa mảnh giấy bên phải nếp gấp, phần viền ngoài sau khi cắt gồm:\\\\'
        '- Nửa cạnh đáy phía dưới: $%s\\text{ cm}$;\\\\'
        '- Cạnh đứng bên phải còn lại: $%s - %s = %s\\text{ cm}$;\\\\'
        '- Cạnh xiên vừa cắt: $%s\\text{ cm}$;\\\\'
        '- Nửa cạnh trên còn lại: $%s - %s = %s\\text{ cm}$.\\\\'
        'Tổng độ dài đường viền nửa bên phải là: $%s + %s + %s + %s = %s\\text{ (cm)}$.\\\\'
        'Khi mở ra, hình đối xứng có hai nửa chồng khít qua trục nếp gấp nên chu vi hình lục giác là: $2 \\cdot %s = %s\\text{ (cm)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (a, b, c_2, b - c_2, e, a, c_1, a - c_1, a, b - c_2, e, a - c_1, cv // 2, cv // 2, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
