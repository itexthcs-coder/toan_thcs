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

def bt_dang5_p2_b2_c5_hh6(self):
    # Dạng 5: Phân tích tính đối xứng tâm và đối xứng trục của bốn hình trên lưới ô vuông (kiểu Bài 5.7, TikZ)
    names = ['Hình $1$', 'Hình $2$', 'Hình $3$', 'Hình $4$']
    specs = [
        ('elip', '\\draw[step=0.4cm, black!25, very thin] (0,0) grid (2.4,2.4);\n\\draw[line width=1pt] (1.2,1.2) ellipse (0.95 and 0.6);\n\\draw[line width=1pt] (1.2,1.2) ellipse (0.6 and 0.95);'),
        ('canh4', '\\draw[step=0.4cm, black!25, very thin] (0,0) grid (2.4,2.4);\n\\draw[line width=1pt] (1.2,1.2)--(1.2,2.0)--(1.6,2.0)--cycle;\n\\draw[line width=1pt] (1.2,1.2)--(2.0,1.2)--(2.0,0.8)--cycle;\n\\draw[line width=1pt] (1.2,1.2)--(1.2,0.4)--(0.8,0.4)--cycle;\n\\draw[line width=1pt] (1.2,1.2)--(0.4,1.2)--(0.4,1.6)--cycle;'),
        ('canh3', '\\draw[step=0.4cm, black!25, very thin] (0,0) grid (2.4,2.4);\n\\draw[line width=1pt] (1.2,1.2)--(1.05,2.05)--(1.35,2.05)--cycle;\n\\draw[line width=1pt] (1.2,1.2)--(0.4,0.85)--(0.55,0.6)--cycle;\n\\draw[line width=1pt] (1.2,1.2)--(2.0,0.85)--(1.85,0.6)--cycle;'),
        ('ngugiac', '\\draw[step=0.4cm, black!25, very thin] (0,0) grid (2.4,2.4);\n\\draw[line width=1pt] (1.2,2.1)--(2.1,1.4)--(1.75,0.4)--(0.65,0.4)--(0.3,1.4)--cycle;')
    ]
    random.shuffle(specs)
    mp = {sp[0]: names[i] for i, sp in enumerate(specs)}

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(0,0)}]\n%s\n\\node[below] at (1.2,-0.15) {%s};\n\\end{scope}\n'
        '\\begin{scope}[shift={(2.9,0)}]\n%s\n\\node[below] at (1.2,-0.15) {%s};\n\\end{scope}\n'
        '\\begin{scope}[shift={(5.8,0)}]\n%s\n\\node[below] at (1.2,-0.15) {%s};\n\\end{scope}\n'
        '\\begin{scope}[shift={(8.7,0)}]\n%s\n\\node[below] at (1.2,-0.15) {%s};\n\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (specs[0][1], names[0], specs[1][1], names[1], specs[2][1], names[2], specs[3][1], names[3])
    )

    n_elip, n_c4, n_c3, n_ng = mp['elip'], mp['canh4'], mp['canh3'], mp['ngugiac']

    noidungcauhoi = (
        'Quan sát bốn hình vẽ trên lưới ô vuông dưới đây. Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (tikz)
    )

    l1 = [
        ('\\True Có đúng $2$ hình trong bốn hình trên là hình có tâm đối xứng',
         'Đúng. %s (hai hình bầu dục vuông góc đồng tâm) và %s (chong chóng $4$ cánh quay đều) có tâm đối xứng; còn %s ($3$ cánh) và %s (ngũ giác đều) không có tâm đối xứng.' % (n_elip, n_c4, n_c3, n_ng)),
        ('Cả $4$ hình trên đều là hình có tâm đối xứng',
         'Sai. Chỉ có %s và %s có tâm đối xứng; %s và %s không có tâm đối xứng.' % (n_elip, n_c4, n_c3, n_ng))
    ]
    l2 = [
        ('\\True %s có tâm đối xứng ở chính giữa nhưng không có trục đối xứng' % (n_c4),
         'Đúng. %s là chong chóng $4$ cánh lệch về một chiều quay nên khi quay $180^\\circ$ quanh tâm sẽ chồng khít lên chính nó (có tâm đối xứng), nhưng khi gấp theo bất kì đường nào cũng bị ngược chiều cánh (không có trục đối xứng).' % (n_c4)),
        ('%s có $4$ trục đối xứng và $1$ tâm đối xứng' % (n_c4),
         'Sai. Vì các cánh của %s đều nghiêng về một chiều quay nên %s không có trục đối xứng nào.' % (n_c4, n_c4))
    ]
    l3 = [
        ('\\True %s vừa có tâm đối xứng vừa có trục đối xứng' % (n_elip),
         'Đúng. %s có tâm đối xứng ở chính giữa và có $4$ trục đối xứng (ngang, dọc và hai đường chéo $45^\\circ$).' % (n_elip)),
        ('%s là hình có tâm đối xứng' % (n_ng),
         'Sai. %s là hình ngũ giác cân đối có trục đối xứng thẳng đứng, nhưng khi quay nửa vòng đỉnh nhọn chúc xuống dưới nên không có tâm đối xứng.' % (n_ng))
    ]
    l4 = [
        ('\\True %s ($3$ cánh đều) không có tâm đối xứng' % (n_c3),
         'Đúng. Khi quay %s một nửa vòng quanh tâm ở giữa, cánh hướng lên trên quay xuống dưới không trùng với cánh nào nên %s không có tâm đối xứng.' % (n_c3, n_c3)),
        ('%s không có trục đối xứng nào' % (n_ng),
         'Sai. %s có trục đối xứng thẳng đứng đi qua đỉnh nhọn ở trên cùng và trung điểm cạnh đáy dưới.' % (n_ng))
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
