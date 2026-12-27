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

def bt_dang13_p2_b2_c5_hh6(self):
    # Dạng 13: Phân tích tính đối xứng của chong chóng 4 cánh và 3 cánh lệch chiều (TikZ)
    a1 = random.choice([4, 6, 8])
    b1 = random.choice([2, 3, 4])
    a2 = random.choice([4, 6])
    b2 = random.choice([2, 3])
    s1_one = (a1 * b1) // 2
    s1_all = 4 * s1_one
    s2_one = (a2 * b2) // 2
    s2_all = 3 * s2_one

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(-2.6,0)}]\n'
        '\\foreach \\ang in {0,90,180,270}{\n'
        '  \\begin{scope}[rotate=\\ang]\n'
        '    \\fill[black!15] (0,0)--(1.5,0)--(1.5,0.65)--cycle;\n'
        '    \\draw[line width=1pt] (0,0)--(1.5,0)--(1.5,0.65)--cycle;\n'
        '  \\end{scope}\n'
        '}\n'
        '\\fill (0,0) circle (1.3pt) node[below left] {$O$};\n'
        '\\node at (0,-2.05) {Hình $(H_1)$};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(2.6,0)}]\n'
        '\\foreach \\ang in {0,120,240}{\n'
        '  \\begin{scope}[rotate=\\ang]\n'
        '    \\fill[black!15] (0,0)--(1.5,0)--(1.5,0.65)--cycle;\n'
        '    \\draw[line width=1pt] (0,0)--(1.5,0)--(1.5,0.65)--cycle;\n'
        '  \\end{scope}\n'
        '}\n'
        '\\fill (0,0) circle (1.3pt) node[below left] {$I$};\n'
        '\\node at (0,-2.05) {Hình $(H_2)$};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho chong chóng $(H_1)$ gồm $4$ cánh tam giác vuông bằng nhau quay đều quanh đỉnh chung $O$, mỗi cánh có hai cạnh góc vuông là $%s\\text{ cm}$ và $%s\\text{ cm}$; và chong chóng $(H_2)$ gồm $3$ cánh tam giác vuông bằng nhau quay đều quanh đỉnh chung $I$, mỗi cánh có hai cạnh góc vuông là $%s\\text{ cm}$ và $%s\\text{ cm}$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (a1, b1, a2, b2, tikz)
    )

    l1 = [
        ('\\True Hình $(H_1)$ có tâm đối xứng là điểm $O$',
         'Đúng. Khi quay hình $(H_1)$ quanh $O$ một nửa vòng ($180^\\circ$), hai cặp cánh đối diện nhau đổi chỗ và chồng khít lên nhau, nên $O$ là tâm đối xứng của $(H_1)$.'),
        ('Hình $(H_1)$ không có tâm đối xứng vì các cánh bị vát lệch về một phía',
         'Sai. Dù các cánh vát lệch chiều quay, phép quay nửa vòng ($180^\\circ$) quanh $O$ vẫn đưa hai cặp cánh đối nhau chồng khít lên nhau nên $O$ vẫn là tâm đối xứng của $(H_1)$.')
    ]
    l2 = [
        ('\\True Hình $(H_1)$ không có trục đối xứng nào',
         'Đúng. Do $4$ cánh tam giác vuông cùng cuộn theo một chiều quay nên không có đường thẳng nào chia hình $(H_1)$ thành hai phần đối xứng nhau.'),
        ('Hình $(H_1)$ có đúng $2$ trục đối xứng đi qua tâm $O$',
         'Sai. Các cánh vát lệch chiều làm mất tính đối xứng trục; hình $(H_1)$ có tâm đối xứng $O$ nhưng không có trục đối xứng nào.')
    ]
    l3 = [
        ('\\True Hình $(H_2)$ không có tâm đối xứng và cũng không có trục đối xứng',
         'Đúng. Khi quay $(H_2)$ nửa vòng quanh $I$, các cánh ở vị trí $0^\\circ, 120^\\circ, 240^\\circ$ chuyển đến $180^\\circ, 300^\\circ, 60^\\circ$ không chồng khít lên hình cũ, nên $(H_2)$ không có tâm đối xứng; đồng thời $3$ cánh cùng lệch một chiều nên cũng không có trục đối xứng.'),
        ('Hình $(H_2)$ có tâm đối xứng là điểm $I$ vì $3$ cánh gắn đối đều quanh $I$',
         'Sai. Chữ số cánh lẻ ($3$ cánh) khiến khi quay nửa vòng quanh $I$, hình $(H_2)$ không chồng khít lên chính nó nên không có tâm đối xứng.')
    ]
    l4 = [
        ('\\True Tổng diện tích các cánh của $(H_1)$ bằng $%s\\text{ cm}^2$, còn của $(H_2)$ bằng $%s\\text{ cm}^2$' % (s1_all, s2_all),
         'Đúng. Mỗi cánh của $(H_1)$ có diện tích $\\dfrac{%s \\cdot %s}{2} = %s\\text{ cm}^2$, nên $4$ cánh có tổng diện tích $4 \\cdot %s = %s\\text{ cm}^2$. Tương tự, tổng diện tích $3$ cánh của $(H_2)$ là $3 \\cdot \\dfrac{%s \\cdot %s}{2} = %s\\text{ cm}^2$.' % (a1, b1, s1_one, s1_one, s1_all, a2, b2, s2_all)),
        ('Tổng diện tích các cánh của $(H_1)$ bằng $%s\\text{ cm}^2$, còn của $(H_2)$ bằng $%s\\text{ cm}^2$' % (2 * s1_all, s2_all),
         'Sai. Diện tích một tam giác vuông bằng một nửa tích hai cạnh góc vuông, nên tổng diện tích $4$ cánh của $(H_1)$ là $4 \\cdot %s = %s\\text{ cm}^2$ (không phải $%s\\text{ cm}^2$).' % (s1_one, s1_all, 2 * s1_all))
    ]

    while True:
        a1o, lg1 = random.choice(l1)
        a2o, lg2 = random.choice(l2)
        a3o, lg3 = random.choice(l3)
        a4o, lg4 = random.choice(l4)
        ds = [(a1o, lg1), (a2o, lg2), (a3o, lg3), (a4o, lg4)]
        count_true_answers = sum(1 for opt, _ in ds if opt.startswith('\\True'))
        if 1 <= count_true_answers <= 3:
            break

    random.shuffle(ds)
    sa = [opt for opt, _ in ds]
    ss = [lg for _, lg in ds]

    loigiai = ''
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
