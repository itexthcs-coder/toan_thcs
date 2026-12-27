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

def bt_dang9_p2_b1_c5_hh6(self):
    # Dạng 9: Phân tích hình ngũ giác ghép từ hình vuông và tam giác đều (TikZ)
    a = random.choice([3, 4, 5, 6, 7, 8])
    cv = 5 * a

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (C) at (2.4,0);\n'
        '\\coordinate (B) at (2.4,2.4);\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\coordinate (E) at (1.2,4.48);\n'
        '\\draw[line width=1pt] (A)--(D)--(C)--(B)--(E)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (A)--(B);\n'
        '\\fill (A) circle (1pt) node[left] {$A$};\n'
        '\\fill (B) circle (1pt) node[right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (E) circle (1pt) node[above] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình $(H)$ là phần viền ngoài của hình ngũ giác $AEBCD$ được tạo thành bằng cách ghép hình vuông $ABCD$ cạnh $%s\\text{ cm}$ với tam giác đều $ABE$ có cạnh chung $AB$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (a, tikz)
    )

    l1 = [
        ('\\True Hình $(H)$ có đúng $1$ trục đối xứng là đường thẳng đi qua đỉnh $E$ và trung điểm cạnh $CD$',
         'Đúng. Đường thẳng đi qua $E$ và trung điểm của $AB, CD$ chia cả tam giác đều $ABE$ và hình vuông $ABCD$ thành hai nửa chồng khít lên nhau. Không có đường nào khác làm hai phần của ngũ giác $AEBCD$ chồng khít.'),
        ('Hình $(H)$ có $3$ trục đối xứng vì ghép từ các đa giác đều',
         'Sai. Do tam giác đều $ABE$ chỉ nằm trên một cạnh $AB$ nên các trục đối xứng khác của hình vuông và tam giác đều không còn giữ đối xứng cho toàn bộ hình $(H)$. Hình $(H)$ chỉ có đúng $1$ trục đối xứng.')
    ]
    l2 = [
        ('\\True Đường thẳng chứa cạnh $AB$ không phải là trục đối xứng của hình $(H)$',
         'Đúng. Phía trên đường thẳng $AB$ là hình tam giác $ABE$, còn phía dưới là hình vuông $ABCD$ nên khi gấp theo $AB$ hai phần không chồng khít lên nhau.'),
        ('Đường thẳng đi qua trung điểm của $AD$ và $BC$ là một trục đối xứng của hình $(H)$',
         'Sai. Đường thẳng đi qua trung điểm của $AD$ và $BC$ chỉ là trục đối xứng của riêng hình vuông $ABCD$, không đối xứng cho hình $(H)$ vì phía trên có đỉnh nhọn $E$.')
    ]
    l3 = [
        ('\\True Chu vi của hình $(H)$ bằng $%s\\text{ cm}$ và khi gấp theo trục đối xứng, cạnh $EA$ chồng khít lên cạnh $EB$' % (cv),
         'Đúng. Hình $(H)$ có $5$ cạnh ngoài cùng bằng $%s\\text{ cm}$ ($EA, AD, DC, CB, BE$) nên chu vi là $5 \\cdot %s = %s\\text{ cm}$. Qua trục đối xứng đi qua $E$, cạnh $EA$ chồng khít lên $EB$.' % (a, a, cv)),
        ('Chu vi của hình $(H)$ bằng $%s\\text{ cm}$' % (7 * a),
         'Sai. Đoạn $AB$ nằm bên trong hình ngũ giác không tính vào viền ngoài nên chu vi của hình $(H)$ là $5 \\cdot %s = %s\\text{ cm}$.' % (a, cv))
    ]
    l4 = [
        ('\\True Số đo góc $\\widehat{EBC}$ bằng $150^\\circ$ và bằng số đo góc $\\widehat{EAD}$',
         'Đúng. Ta có $\\widehat{EBC} = \\widehat{EBA} + \\widehat{ABC} = 60^\\circ + 90^\\circ = 150^\\circ$. Theo tính đối xứng trục, $\\widehat{EAD} = \\widehat{EBC} = 150^\\circ$.'),
        ('Số đo góc $\\widehat{EBC}$ bằng $120^\\circ$',
         'Sai. Ta có $\\widehat{EBA} = 60^\\circ$ (góc tam giác đều) và $\\widehat{ABC} = 90^\\circ$ (góc hình vuông) nên $\\widehat{EBC} = 60^\\circ + 90^\\circ = 150^\\circ$.')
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
