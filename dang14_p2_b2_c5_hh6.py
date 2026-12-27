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

def bt_dang14_p2_b2_c5_hh6(self):
    # Dạng 14: Phân tích tâm đối xứng của hình tròn chứa hình vuông và hình tròn chứa tam giác đều (TikZ)
    r = random.choice([3, 4, 5, 6, 7])
    d = 2 * r
    sq_area = 2 * r * r
    b = random.choice([4, 6, 8, 10])
    tri_perim = 3 * b

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(-2.6,0)}]\n'
        '\\draw[line width=1pt] (0,0) circle (1.6cm);\n'
        '\\coordinate (A) at (45:1.6);\n'
        '\\coordinate (B) at (135:1.6);\n'
        '\\coordinate (C) at (225:1.6);\n'
        '\\coordinate (D) at (315:1.6);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (A)--(C) (B)--(D);\n'
        '\\fill (0,0) circle (1.2pt) node[above] {$O$};\n'
        '\\fill (A) circle (1pt) node[above right] {$A$};\n'
        '\\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below left] {$C$};\n'
        '\\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\node at (0,-2.2) {Hình $(H_1)$};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(2.6,0)}]\n'
        '\\draw[line width=1pt] (0,0) circle (1.6cm);\n'
        '\\coordinate (M) at (90:1.6);\n'
        '\\coordinate (N) at (210:1.6);\n'
        '\\coordinate (P) at (330:1.6);\n'
        '\\draw[line width=1pt] (M)--(N)--(P)--cycle;\n'
        '\\fill (0,0) circle (1.2pt) node[below] {$I$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$};\n'
        '\\fill (N) circle (1pt) node[below left] {$N$};\n'
        '\\fill (P) circle (1pt) node[below right] {$P$};\n'
        '\\node at (0,-2.2) {Hình $(H_2)$};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình $(H_1)$ gồm đường tròn tâm $O$ bán kính $%s\\text{ cm}$ và hình vuông $ABCD$ có bốn đỉnh nằm trên đường tròn đó; hình $(H_2)$ gồm đường tròn tâm $I$ và tam giác đều $MNP$ cạnh $%s\\text{ cm}$ có ba đỉnh nằm trên đường tròn đó (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (r, b, tikz)
    )

    l1 = [
        ('\\True Hình $(H_1)$ vừa có tâm đối xứng là $O$, vừa có $4$ trục đối xứng',
         'Đúng. Cả đường tròn tâm $O$ và hình vuông $ABCD$ đều nhận $O$ làm tâm đối xứng và nhận $4$ đường thẳng (hai đường chéo $AC, BD$ và hai đường trung trực các cạnh đối) làm trục đối xứng.'),
        ('Hình $(H_1)$ chỉ có tâm đối xứng $O$ mà không có trục đối xứng',
         'Sai. Hình vuông $ABCD$ cùng đường tròn tâm $O$ có chung $4$ trục đối xứng đi qua $O$ và chung tâm đối xứng $O$.')
    ]
    l2 = [
        ('\\True Hình $(H_2)$ không có tâm đối xứng vì tam giác đều $MNP$ không có tâm đối xứng',
         'Đúng. Dù đường tròn tâm $I$ có tâm đối xứng $I$, nhưng khi quay tam giác đều $MNP$ nửa vòng quanh $I$, đỉnh $M$ quay xuống đối diện phía dưới, không chồng khít lên tam giác $MNP$ nên cả hình $(H_2)$ không có tâm đối xứng.'),
        ('Hình $(H_2)$ có tâm đối xứng là $I$ vì $I$ là tâm đường tròn đi qua $M, N, P$',
         'Sai. Tâm đối xứng của cả hình phải đưa mọi điểm của tam giác $MNP$ về chính tam giác đó; quay nửa vòng quanh $I$ làm tam giác $MNP$ bị lộn ngược nên $I$ không phải tâm đối xứng của $(H_2)$.')
    ]
    l3 = [
        ('\\True Hình $(H_2)$ có đúng $3$ trục đối xứng đi qua điểm $I$',
         'Đúng. Ba trục đối xứng của tam giác đều $MNP$ đều đi qua tâm $I$ của đường tròn nên cũng là $3$ trục đối xứng của cả hình $(H_2)$.'),
        ('Hình $(H_2)$ có vô số trục đối xứng vì đường tròn tâm $I$ có vô số trục đối xứng',
         'Sai. Trục đối xứng của $(H_2)$ phải đồng thời là trục đối xứng của tam giác đều $MNP$, do đó chỉ có đúng $3$ trục đối xứng.')
    ]
    l4 = [
        ('\\True Diện tích hình vuông $ABCD$ bằng $%s\\text{ cm}^2$ và chu vi tam giác đều $MNP$ bằng $%s\\text{ cm}$' % (sq_area, tri_perim),
         'Đúng. Đường chéo hình vuông bằng đường kính đường tròn: $AC = BD = 2 \\cdot %s = %s\\text{ cm}$, nên diện tích hình vuông $ABCD$ (như hình thoi) là $\\dfrac{%s \\cdot %s}{2} = %s\\text{ cm}^2$. Chu vi tam giác đều $MNP$ là $3 \\cdot %s = %s\\text{ cm}$.' % (r, d, d, d, sq_area, b, tri_perim)),
        ('Diện tích hình vuông $ABCD$ bằng $%s\\text{ cm}^2$ và chu vi tam giác đều $MNP$ bằng $%s\\text{ cm}$' % (d * d, tri_perim),
         'Sai. Hình vuông $ABCD$ có độ dài hai đường chéo là $%s\\text{ cm}$, nên diện tích bằng $\\dfrac{%s \\cdot %s}{2} = %s\\text{ cm}^2$ (không phải $%s\\text{ cm}^2$).' % (d, d, d, sq_area, d * d))
    ]

    while True:
        a1, lg1 = random.choice(l1)
        a2, lg2 = random.choice(l2)
        a3, lg3 = random.choice(l3)
        a4, lg4 = random.choice(l4)
        ds = [(a1, lg1), (a2, lg2), (a3, lg3), (a4, lg4)]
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
