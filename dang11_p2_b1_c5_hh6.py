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

def bt_dang11_p2_b1_c5_hh6(self):
    # Dạng 11: Hoàn thiện hình trên lưới ô vuông để nhận đường thẳng d làm trục đối xứng (TikZ)
    mau = random.choice(['m4', 'm5', 'm3'])
    canh_o = random.choice([1, 2, 3])
    s_o = canh_o * canh_o

    if mau == 'm4':
        k = 4
        cells = [(0.5, 0.5), (1.0, 0.5), (1.0, 1.0), (1.0, 1.5)]
        max_cols = 2
    elif mau == 'm5':
        k = 5
        cells = [(0.5, 0.5), (0.5, 1.0), (1.0, 1.0), (1.0, 1.5), (0.0, 1.0)]
        max_cols = 3
    else:
        k = 3
        cells = [(0.5, 0.5), (1.0, 0.5), (0.5, 1.0)]
        max_cols = 2
    max_dist = max_cols * canh_o

    fills = ''.join([
        '\\fill[black!25] (%s,%s) rectangle (%s,%s);\n\\draw[line width=0.9pt] (%s,%s) rectangle (%s,%s);\n'
        % (x, y, x + 0.5, y + 0.5, x, y, x + 0.5, y + 0.5)
        for x, y in cells
    ])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=0.5cm, black!30, very thin] (0,0) grid (3.0,2.5);\n'
        '%s'
        '\\draw[line width=1.1pt, dashed] (1.5,-0.25)--(1.5,2.75) node[above] {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (fills)
    )

    tong_o = 2 * k
    dt_sau = tong_o * s_o

    noidungcauhoi = (
        'Trên lưới ô vuông (mỗi ô vuông nhỏ có cạnh bằng $%s\\text{ cm}$) cho phần hình đã tô xám gồm $%s$ ô vuông nhỏ nằm bên trái trục $d$ (như hình vẽ). Bạn An muốn tô thêm ít nhất số ô vuông nhỏ bên phải $d$ để thu được một hình hoàn chỉnh nhận $d$ làm trục đối xứng. Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (canh_o, k, tikz)
    )

    l1 = [
        ('\\True Hình ban đầu (chỉ gồm $%s$ ô vuông bên trái $d$) chưa nhận đường thẳng $d$ làm trục đối xứng' % (k),
         'Đúng. Bên trái đường thẳng $d$ có $%s$ ô tô xám, bên phải $d$ không có ô nào nên khi gấp theo $d$, hai phần không chồng khít lên nhau.' % (k)),
        ('Hình ban đầu đã nhận đường thẳng $d$ làm trục đối xứng',
         'Sai. Phía bên phải đường thẳng $d$ chưa có các ô đối xứng tương ứng nên chưa có trục đối xứng $d$.')
    ]
    l2 = [
        ('\\True Số ô vuông nhỏ ít nhất cần tô thêm ở bên phải $d$ là $%s$ ô vuông' % (k),
         'Đúng. Vì toàn bộ $%s$ ô ban đầu đều nằm hẳn về bên trái đường thẳng $d$, nên mỗi ô cần một ô đối xứng tương ứng qua $d$. Vậy cần tô thêm ít nhất $%s$ ô vuông.' % (k, k)),
        ('Số ô vuông nhỏ ít nhất cần tô thêm ở bên phải $d$ là $%s$ ô vuông' % (k + 1),
         'Sai. Chỉ cần tô thêm đúng $%s$ ô vuông đối xứng với $%s$ ô đã cho qua đường thẳng $d$.' % (k, k))
    ]
    l3 = [
        ('\\True Hình hoàn chỉnh sau khi tô thêm có tất cả $%s$ ô vuông nhỏ và tổng diện tích bằng $%s\\text{ cm}^2$' % (tong_o, dt_sau),
         'Đúng. Tổng số ô vuông của hình đối xứng là $%s + %s = %s$ ô. Mỗi ô cạnh $%s\\text{ cm}$ có diện tích $%s\\text{ cm}^2$ nên tổng diện tích bằng $%s \\cdot %s = %s\\text{ cm}^2$.' % (k, k, tong_o, canh_o, s_o, tong_o, s_o, dt_sau)),
        ('Tổng diện tích của hình hoàn chỉnh sau khi tô thêm bằng $%s\\text{ cm}^2$' % (k * s_o),
         'Sai. Diện tích ban đầu là $%s\\text{ cm}^2$, sau khi tô thêm $%s$ ô đối xứng thì tổng diện tích là $%s\\text{ cm}^2$.' % (k * s_o, k, dt_sau))
    ]
    l4 = [
        ('\\True Cạnh ngoài cùng bên phải của hình hoàn chỉnh sẽ nằm cách trục $d$ đúng $%s\\text{ cm}$ ($%s$ ô vuông)' % (max_dist, max_cols),
         'Đúng. Phép gấp theo trục $d$ bảo toàn khoảng cách đến $d$; phần bên trái vươn xa nhất cách $d$ là $%s$ ô ($%s\\text{ cm}$) nên phần bên phải cũng cách $d$ tối đa $%s\\text{ cm}$.' % (max_cols, max_dist, max_dist)),
        ('Sau khi tô thêm ít nhất, đường thẳng $d$ chia hình hoàn chỉnh thành hai phần có diện tích khác nhau',
         'Sai. Đường thẳng $d$ là trục đối xứng nên chia hình hoàn chỉnh thành hai phần chồng khít nhau, do đó diện tích hai phần bằng nhau.')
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
