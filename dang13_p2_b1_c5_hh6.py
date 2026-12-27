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

def bt_dang13_p2_b1_c5_hh6(self):
    # Dạng 13: Phân tích hình tròn ngoại tiếp tam giác đều và hình lục giác đều (TikZ)
    loai = random.choice(['tg_deu', 'lg_deu'])
    r = random.choice([4, 5, 6, 8, 10])

    if loai == 'tg_deu':
        k = 3
        ten_da = 'tam giác đều $ABC$'
        truc_vi_du = '$OA$'
        truc_sai = 'đi qua $O$ và song song với cạnh $BC$'
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (90:1.7);\n'
            '\\coordinate (B) at (210:1.7);\n'
            '\\coordinate (C) at (330:1.7);\n'
            '\\draw[line width=1pt] (O) circle (1.7);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\fill (O) circle (1.2pt) node[below] {$O$};\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        mota_truc = 'đều đi qua tâm $O$, gồm $3$ đường thẳng đi qua mỗi đỉnh ($A, B, C$) và trung điểm cạnh đối diện'
        giai_sai_song = 'Đường thẳng qua $O$ song song với $BC$ chia tam giác $ABC$ thành một tam giác nhỏ ở trên và một hình thang ở dưới nên không làm hai phần chồng khít khi gấp.'
    else:
        k = 6
        ten_da = 'hình lục giác đều $ABCDEF$'
        truc_vi_du = '$AD$'
        truc_sai = 'chứa đường chéo phụ $AC$'
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (120:1.7);\n'
            '\\coordinate (B) at (60:1.7);\n'
            '\\coordinate (C) at (0:1.7);\n'
            '\\coordinate (D) at (-60:1.7);\n'
            '\\coordinate (E) at (-120:1.7);\n'
            '\\coordinate (F) at (180:1.7);\n'
            '\\draw[line width=1pt] (O) circle (1.7);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
            '\\fill (O) circle (1.2pt) node[below] {$O$};\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below right] {$D$};\n'
            '\\fill (E) circle (1pt) node[below left] {$E$};\n'
            '\\fill (F) circle (1pt) node[left] {$F$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        mota_truc = 'đều đi qua tâm $O$, gồm $3$ đường chéo chính và $3$ đường thẳng đi qua trung điểm các cặp cạnh đối diện'
        giai_sai_song = 'Đường thẳng $AC$ không đi qua tâm $O$ (là đường chéo phụ), không phải trục đối xứng của hình tròn và cũng không phải trục đối xứng của lục giác đều.'

    noidungcauhoi = (
        'Cho hình $(H)$ gồm đường tròn tâm $O$ bán kính $R = %s\\text{ cm}$ và %s có tất cả các đỉnh nằm trên đường tròn (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (r, ten_da, tikz)
    )

    l1 = [
        ('\\True Đường tròn tâm $O$ có vô số trục đối xứng, mỗi trục là một đường thẳng đi qua tâm $O$',
         'Đúng. Mọi đường thẳng đi qua tâm $O$ đều chia đường tròn thành hai nửa chồng khít lên nhau nên đường tròn có vô số trục đối xứng.'),
        ('Đường tròn tâm $O$ chỉ có đúng $%s$ trục đối xứng giống như %s' % (k, ten_da),
         'Sai. Đường tròn có vô số trục đối xứng, không phải chỉ có $%s$ trục.' % (k))
    ]
    l2 = [
        ('\\True Cả hình $(H)$ (gồm đường tròn và %s) có đúng $%s$ trục đối xứng' % (ten_da, k),
         'Đúng. Vì mọi trục đối xứng của %s %s nên cũng là trục đối xứng của hình tròn tâm $O$. Do đó hình $(H)$ có đúng $%s$ trục đối xứng.' % (ten_da, mota_truc, k)),
        ('Cả hình $(H)$ có vô số trục đối xứng vì chứa đường tròn tâm $O$',
         'Sai. Khi xét cả hình $(H)$, một đường thẳng chỉ là trục đối xứng chung nếu nó đồng thời là trục đối xứng của cả đường tròn và %s, nên chỉ có đúng $%s$ trục đối xứng.' % (ten_da, k))
    ]
    l3 = [
        ('\\True Đường thẳng %s là một trục đối xứng của hình $(H)$' % (truc_vi_du),
         'Đúng. Đường thẳng %s vừa đi qua tâm $O$ (nên là trục đối xứng của hình tròn) vừa là trục đối xứng của %s.' % (truc_vi_du, ten_da)),
        ('Đường thẳng %s là một trục đối xứng của hình $(H)$' % (truc_sai),
         'Sai. %s' % (giai_sai_song))
    ]
    l4 = [
        ('\\True Mọi trục đối xứng của hình $(H)$ đều đi qua điểm $O$',
         'Đúng. Để là trục đối xứng của đường tròn tâm $O$, đường thẳng bắt buộc phải đi qua tâm $O$.'),
        ('Đường kính của đường tròn tâm $O$ có độ dài bằng $%s\\text{ cm}$' % (r),
         'Sai. Đường tròn có bán kính $R = %s\\text{ cm}$ nên đường kính bằng $2R = %s\\text{ cm}$.' % (r, 2 * r))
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
