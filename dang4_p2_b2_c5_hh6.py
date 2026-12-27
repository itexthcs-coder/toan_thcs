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

def bt_dang4_p2_b2_c5_hh6(self):
    # Dạng 4: Đường thẳng bất kì đi qua tâm đối xứng O chia đôi hình chữ nhật (TikZ)
    a = random.choice([8, 10, 12, 14])
    b = random.choice([4, 6])
    while b >= a:
        b = 4
    am = random.choice([2, 3])
    s_hcn = a * b
    s_nua = s_hcn // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.2);\n'
        '\\coordinate (B) at (4.4,2.2);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (M) at (1.2,2.2);\n'
        '\\coordinate (N) at (3.2,0);\n'
        '\\coordinate (O) at (2.2,1.1);\n'
        '\\fill[black!14] (A)--(M)--(N)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.9pt, dashed] (0.9,2.65)--(3.5,-0.45) node[below right] {$d$};\n'
        '\\fill (O) circle (1.2pt) node[below left] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\fill (N) circle (1pt) node[below left] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình chữ nhật $ABCD$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và tâm đối xứng $O$. Đường thẳng $d$ đi qua $O$ (không vuông góc với $AB$) cắt cạnh $AB$ tại $M$ và cạnh $CD$ tại $N$, biết $AM = %s\\text{ cm}$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (a, b, am, tikz)
    )

    l1 = [
        ('\\True Khi quay hình chữ nhật một nửa vòng quanh $O$, đoạn thẳng $AM$ chồng khít lên đoạn thẳng $CN$, nên $CN = %s\\text{ cm}$' % (am),
         'Đúng. Phép quay nửa vòng quanh $O$ biến $A \\to C$, $B \\to D$ và biến đường thẳng $d$ qua $O$ thành chính nó, nên $M$ chồng khít lên $N$. Do đó $CN = AM = %s\\text{ cm}$.' % (am)),
        ('Độ dài đoạn thẳng $CN$ bằng $%s\\text{ cm}$' % (a - am),
         'Sai. Qua phép quay nửa vòng quanh tâm đối xứng $O$, đoạn $AM$ chồng khít lên $CN$ (còn $MB$ chồng khít lên $ND$) nên $CN = AM = %s\\text{ cm}$ và $ND = MB = %s\\text{ cm}$.' % (am, a - am))
    ]
    l2 = [
        ('\\True Diện tích hình thang $AMND$ bằng $%s\\text{ cm}^2$' % (s_nua),
         'Đúng. Khi quay nửa vòng quanh $O$, hình thang $AMND$ chồng khít lên hình thang $CNMB$, nên $S_{AMND} = \\dfrac{S_{ABCD}}{2} = \\dfrac{%s \\cdot %s}{2} = %s\\text{ cm}^2$.' % (a, b, s_nua)),
        ('Diện tích hình thang $AMND$ nhỏ hơn diện tích hình thang $CNMB$ vì $AM < MB$',
         'Sai. Hai hình thang $AMND$ và $CNMB$ chồng khít lên nhau khi quay nửa vòng quanh $O$ nên có diện tích bằng nhau (cùng bằng $%s\\text{ cm}^2$).' % (s_nua))
    ]
    l3 = [
        ('\\True Hai hình thang $AMND$ và $CNMB$ có chu vi bằng nhau',
         'Đúng. Vì $AMND$ và $CNMB$ chồng khít lên nhau khi quay nửa vòng quanh $O$ nên mọi cạnh tương ứng của chúng đều bằng nhau ($AM = CN$, $ND = MB$, $AD = BC$ và chung $MN$), do đó chu vi hai hình bằng nhau.'),
        ('Đường thẳng $d$ là một trục đối xứng của hình chữ nhật $ABCD$',
         'Sai. Vì $d$ không vuông góc với $AB$, nếu gấp hình chữ nhật theo $d$ thì $A$ và $C$ không trùng với góc tương ứng nên $d$ không phải trục đối xứng của $ABCD$.')
    ]
    l4 = [
        ('\\True Độ dài đoạn thẳng $DN$ bằng $%s\\text{ cm}$' % (a - am),
         'Đúng. Ta có $DN = CD - CN = %s - %s = %s\\text{ cm}$ (cũng bằng $MB = %s\\text{ cm}$).' % (a, am, a - am, a - am)),
        ('Khi quay nửa vòng quanh $O$, điểm $M$ trùng khít với điểm $D$',
         'Sai. Khi quay nửa vòng quanh $O$, $A$ trùng $C$ nên $M$ nằm trên $AB$ trùng với điểm $N$ trên $CD$ (chứ không trùng với $D$).')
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
