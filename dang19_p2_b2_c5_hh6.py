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

def bt_dang19_p2_b2_c5_hh6(self):
    # Dạng 19: Bài toán thực tế so sánh cánh quạt công nghiệp 4 cánh đối xứng và 3 cánh đều (TikZ)
    r_len = random.choice([40, 50, 60])
    s_canh = random.choice([120, 150, 180])
    s_total_a = 4 * s_canh
    s_total_b = 3 * s_canh

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(-2.6,0)}]\n'
        '\\draw[line width=0.8pt, dashed] (0,0) circle (1.6cm);\n'
        '\\foreach \\ang in {0,90,180,270}{\n'
        '  \\begin{scope}[rotate=\\ang]\n'
        '    \\fill[black!18] (0.25,-0.22) rectangle (1.55,0.22);\n'
        '    \\draw[line width=1pt] (0.25,-0.22) rectangle (1.55,0.22);\n'
        '  \\end{scope}\n'
        '}\n'
        '\\fill[black!30] (0,0) circle (0.28cm);\n'
        '\\draw[line width=1pt] (0,0) circle (0.28cm);\n'
        '\\fill (0,0) circle (1pt) node[below left=4pt] {$O$};\n'
        '\\node at (0,-2.05) {Quạt $(A)$};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(2.6,0)}]\n'
        '\\draw[line width=0.8pt, dashed] (0,0) circle (1.6cm);\n'
        '\\foreach \\ang in {90,210,330}{\n'
        '  \\begin{scope}[rotate=\\ang]\n'
        '    \\fill[black!18] (0.25,-0.22) rectangle (1.55,0.22);\n'
        '    \\draw[line width=1pt] (0.25,-0.22) rectangle (1.55,0.22);\n'
        '  \\end{scope}\n'
        '}\n'
        '\\fill[black!30] (0,0) circle (0.28cm);\n'
        '\\draw[line width=1pt] (0,0) circle (0.28cm);\n'
        '\\fill (0,0) circle (1pt) node[below=6pt] {$I$};\n'
        '\\node at (0,-2.05) {Quạt $(B)$};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một xưởng cơ khí chế tạo hai mẫu cánh quạt thông gió có cùng bán kính quay $%s\\text{ cm}$ và các lá cánh đều là hình chữ nhật giống hệt nhau có diện tích $%s\\text{ cm}^2$ gắn đối xứng quanh trục quay: Quạt $(A)$ có $4$ cánh đặt vuông góc quanh tâm $O$, còn Quạt $(B)$ có $3$ cánh đặt cách đều nhau $120^\\circ$ quanh tâm $I$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (r_len, s_canh, tikz)
    )

    l1 = [
        ('\\True Mặt trước của Quạt $(A)$ có tâm đối xứng là tâm trục quay $O$',
         'Đúng. Khi quay Quạt $(A)$ nửa vòng ($180^\\circ$) quanh $O$, mỗi cặp cánh đối diện đổi chỗ cho nhau nên toàn bộ hình ảnh Quạt $(A)$ chồng khít lên chính nó.'),
        ('Cả Quạt $(A)$ và Quạt $(B)$ đều có tâm đối xứng là tâm trục quay',
         'Sai. Quạt $(B)$ có số cánh lẻ ($3$ cánh) nên khi quay $180^\\circ$ quanh $I$, các cánh chuyển sang vị trí đối diện còn trống chứ không chồng khít lên hình ban đầu.')
    ]
    l2 = [
        ('\\True Quạt $(A)$ có $4$ trục đối xứng, còn Quạt $(B)$ có $3$ trục đối xứng',
         'Đúng. Quạt $(A)$ có $2$ đường kính đi qua tâm của $4$ cánh và $2$ đường phân giác giữa các cánh là $4$ trục đối xứng; Quạt $(B)$ có $3$ trục đối xứng đi dọc theo chính giữa $3$ cánh.'),
        ('Quạt $(B)$ có $3$ trục đối xứng và đồng thời có $1$ tâm đối xứng $I$',
         'Sai. Quạt $(B)$ có $3$ trục đối xứng nhưng không có tâm đối xứng.')
    ]
    l3 = [
        ('\\True Đường kính vùng quét của hai cánh đối diện trên Quạt $(A)$ dài $%s\\text{ cm}$' % (2 * r_len),
         'Đúng. Hai đầu mút của hai cánh đối diện trên Quạt $(A)$ đối xứng nhau qua $O$, nên khoảng cách giữa hai đầu mút là $2 \\cdot %s = %s\\text{ cm}$.' % (r_len, 2 * r_len)),
        ('Khoảng cách từ đầu mút hai cánh đối diện trên Quạt $(A)$ bằng $%s\\text{ cm}$' % (r_len),
         'Sai. Hai đầu mút đối xứng nhau qua $O$ cách đều $O$ một khoảng $%s\\text{ cm}$, nên khoảng cách giữa chúng bằng $2 \\cdot %s = %s\\text{ cm}$.' % (r_len, r_len, 2 * r_len))
    ]
    l4 = [
        ('\\True Tổng diện tích bề mặt các lá cánh của Quạt $(A)$ lớn hơn Quạt $(B)$ đúng $%s\\text{ cm}^2$' % (s_canh),
         'Đúng. Tổng diện tích $4$ cánh của Quạt $(A)$ là $4 \\cdot %s = %s\\text{ cm}^2$, của Quạt $(B)$ là $3 \\cdot %s = %s\\text{ cm}^2$, chênh lệch đúng $1$ cánh là $%s\\text{ cm}^2$.' % (s_canh, s_total_a, s_canh, s_total_b, s_canh)),
        ('Tổng diện tích bề mặt các lá cánh của Quạt $(A)$ là $%s\\text{ cm}^2$' % (s_total_b),
         'Sai. Quạt $(A)$ có $4$ cánh nên tổng diện tích các lá cánh bằng $4 \\cdot %s = %s\\text{ cm}^2$.' % (s_canh, s_total_a))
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
