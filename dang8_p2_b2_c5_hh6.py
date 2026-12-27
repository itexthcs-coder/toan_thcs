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

def bt_dang8_p2_b2_c5_hh6(self):
    # Dạng 8: Phân tích quy trình gấp giấy 3 lần (H5.11-5.12) cắt ngôi sao 4 cánh có tâm đối xứng (TikZ)
    a = random.choice([4, 6, 8, 10])
    nua = a // 2
    canh_sao = random.choice([3, 4, 5, 6])
    cv_sao = 8 * canh_sao

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(0,0)}]\n'
        '\\draw[line width=0.8pt, black!45] (0,0) rectangle (2.2,2.2);\n'
        '\\draw[line width=0.9pt, dashed] (1.1,0)--(1.1,2.2) (0,1.1)--(2.2,1.1);\n'
        '\\draw[line width=0.9pt, dashed] (0,2.2)--(2.2,0);\n'
        '\\fill[black!15] (1.1,1.1)--(0,2.2)--(0,1.1)--cycle;\n'
        '\\draw[line width=1.1pt] (1.1,1.1)--(0,2.2)--(0,1.1)--cycle;\n'
        '\\draw[line width=1pt] (0,1.7)--(0.45,1.75);\n'
        '\\fill (1.1,1.1) circle (1.4pt) node[below right] {$O$};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(5.4,1.1)}]\n'
        '\\fill[black!15] (0,1.3)--(0.35,0.35)--(1.3,0)--(0.35,-0.35)--(0,-1.3)--(-0.35,-0.35)--(-1.3,0)--(-0.35,0.35)--cycle;\n'
        '\\draw[line width=1pt] (0,1.3)--(0.35,0.35)--(1.3,0)--(0.35,-0.35)--(0,-1.3)--(-0.35,-0.35)--(-1.3,0)--(-0.35,0.35)--cycle;\n'
        '\\fill (0,0) circle (1.4pt) node[below right] {$O$};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Từ một tờ giấy hình vuông cạnh $%s\\text{ cm}$ tâm $O$, bạn Minh gấp đôi theo trục đứng rồi gấp đôi theo trục ngang thành hình vuông nhỏ bốn lớp, sau đó gấp chéo tiếp một lần nữa (tạo thành tam giác vuông $8$ lớp tại góc $O$), rồi cắt một nhát thẳng dài $%s\\text{ cm}$ và mở phẳng tờ giấy ra để thu được hình ngôi sao $4$ cánh cân đối (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (a, canh_sao, tikz)
    )

    l1 = [
        ('\\True Giao điểm $O$ của hai nếp gấp vuông góc đầu tiên là tâm đối xứng của hình ngôi sao $4$ cánh',
         'Đúng. Khi quay ngôi sao $4$ cánh một nửa vòng quanh tâm $O$, bốn cánh nhọn đổi chỗ cho nhau từng đôi một và chồng khít lên hình ban đầu.'),
        ('Hình ngôi sao $4$ cánh vừa cắt ra không có tâm đối xứng',
         'Sai. Ngôi sao $4$ cánh đều có tâm đối xứng là tâm $O$ (và $4$ trục đối xứng).')
    ]
    l2 = [
        ('\\True Hình ngôi sao $4$ cánh vừa cắt ra có cả $4$ trục đối xứng (đi qua $O$)',
         'Đúng. Do tờ giấy được gấp theo cả trục đứng, trục ngang và đường chéo, nên hình ngôi sao $4$ cánh mở ra có đủ $4$ trục đối xứng.'),
        ('Hình ngôi sao $4$ cánh vừa cắt ra chỉ có $2$ trục đối xứng',
         'Sai. Ngoài hai trục đứng và ngang, hai đường thẳng chéo đi qua các góc lõm đối diện cũng là trục đối xứng, tổng cộng có $4$ trục đối xứng.')
    ]
    l3 = [
        ('\\True Trước khi gấp chéo lần thứ ba, mảnh giấy hình vuông $4$ lớp có kích thước $%s\\text{ cm} \\times %s\\text{ cm}$' % (nua, nua),
         'Đúng. Hai lần gấp đôi đầu tiên chia đôi mỗi cạnh $%s\\text{ cm}$ thành $\\dfrac{%s}{2} = %s\\text{ cm}$.' % (a, a, nua)),
        ('Diện tích tờ giấy hình vuông ban đầu bằng $%s\\text{ cm}^2$' % (4 * a),
         'Sai. Tờ giấy hình vuông cạnh $%s\\text{ cm}$ có diện tích là $%s \\cdot %s = %s\\text{ cm}^2$.' % (a, a, a, a * a))
    ]
    l4 = [
        ('\\True Chu vi đường viền ngoài của hình ngôi sao $4$ cánh thu được bằng $%s\\text{ cm}$' % (cv_sao),
         'Đúng. Một nhát cắt thẳng dài $%s\\text{ cm}$ đi qua $8$ lớp giấy nên khi mở ra tạo thành $8$ cạnh bằng nhau dài $%s\\text{ cm}$, chu vi là $8 \\cdot %s = %s\\text{ cm}$.' % (canh_sao, canh_sao, canh_sao, cv_sao)),
        ('Chu vi đường viền ngoài của hình ngôi sao $4$ cánh thu được bằng $%s\\text{ cm}$' % (4 * canh_sao),
         'Sai. Mỗi cánh có $2$ cạnh nên cả $4$ cánh có $8$ cạnh bằng nhau dài $%s\\text{ cm}$, tổng chu vi là $8 \\cdot %s = %s\\text{ cm}$.' % (canh_sao, canh_sao, cv_sao))
    ]

    while True:
        a1, lg1 = random.choice(l1)
        a2, lg2 = random.choice(l2)
        a3, lg3 = random.choice(l3)
        a4, lg4 = random.choice(l4)
        answers = [a1, a2, a3, a4]
        if 1 <= sum('\\True' in x for x in answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg1, lg2, lg3, lg4]))
    random.shuffle(combined)
    sa, ss = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sa[0]) + '}\n'
               '{' + str(sa[1]) + '}\n'
               '{' + str(sa[2]) + '}\n'
               '{' + str(sa[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(ss[0]) + '\n'
               '\\item ' + str(ss[1]) + '\n'
               '\\item ' + str(ss[2]) + '\n'
               '\\item ' + str(ss[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
