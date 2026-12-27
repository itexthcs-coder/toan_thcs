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

def bt_dang16_p2_b2_c5_hh6(self):
    # Dạng 16: Bài toán thực tế phân tích tâm đối xứng và trục đối xứng của biển báo giao thông (TikZ)
    d_tron = random.choice([60, 70, 80])
    r_tron = d_tron // 2
    a_tamgiac = random.choice([70, 80, 90])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.75, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '% (1) Cấm đi ngược chiều\n'
        '\\begin{scope}[shift={(-4.5,0)}]\n'
        '\\draw[line width=1.2pt] (0,0) circle (1.0cm);\n'
        '\\fill[black!25] (-0.65,-0.16) rectangle (0.65,0.16);\n'
        '\\draw[line width=0.9pt] (-0.65,-0.16) rectangle (0.65,0.16);\n'
        '\\node at (0,-1.45) {Biển $(1)$};\n'
        '\\end{scope}\n'
        '% (2) Nguy hiểm dấu chấm than\n'
        '\\begin{scope}[shift={(-1.5,0)}]\n'
        '\\draw[line width=1.2pt] (0,0.95)--(-0.95,-0.7)--(0.95,-0.7)--cycle;\n'
        '\\fill[black] (-0.07,0.35) rectangle (0.07,-0.25);\n'
        '\\fill[black] (0,-0.45) circle (0.08);\n'
        '\\node at (0,-1.45) {Biển $(2)$};\n'
        '\\end{scope}\n'
        '% (3) Vòng xoay 3 mũi tên lệch chiều\n'
        '\\begin{scope}[shift={(1.5,0)}]\n'
        '\\draw[line width=1.2pt] (0,0) circle (1.0cm);\n'
        '\\foreach \\ang in {90,210,330}{\n'
        '  \\draw[line width=1.1pt, ->] (\\ang+15:0.62) arc (\\ang+15:\\ang+95:0.62);\n'
        '}\n'
        '\\node at (0,-1.45) {Biển $(3)$};\n'
        '\\end{scope}\n'
        '% (4) Hình thoi mũi tên hai chiều ngang\n'
        '\\begin{scope}[shift={(4.5,0)}]\n'
        '\\draw[line width=1.2pt] (0,1.0)--(-1.0,0)--(0,-1.0)--(1.0,0)--cycle;\n'
        '\\draw[line width=1.2pt, <->] (-0.6,0)--(0.6,0);\n'
        '\\node at (0,-1.45) {Biển $(4)$};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Trong an toàn giao thông, một số biển báo được thiết kế dạng hình học đối xứng để người tham gia giao thông dễ nhận biết từ xa. Biết Biển $(1)$ và Biển $(3)$ là hình tròn đường kính $%s\\text{ cm}$, còn Biển $(2)$ có viền ngoài là tam giác đều cạnh $%s\\text{ cm}$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (d_tron, a_tamgiac, tikz)
    )

    l1 = [
        ('\\True Có đúng $2$ biển báo có tâm đối xứng là Biển $(1)$ và Biển $(4)$',
         'Đúng. Khi quay nửa vòng quanh tâm hình tròn của Biển $(1)$ và quanh tâm hình vuông xoay $45^\\circ$ của Biển $(4)$, mọi chi tiết (thanh ngang, mũi tên hai đầu) đều chồng khít lên chính nó; còn Biển $(2)$ (tam giác đều) và Biển $(3)$ ($3$ mũi tên xoay vòng) không có tâm đối xứng.'),
        ('Có $3$ biển báo có tâm đối xứng gồm Biển $(1)$, Biển $(3)$ và Biển $(4)$',
         'Sai. Biển $(3)$ có $3$ mũi tên sắp xếp cách đều $120^\\circ$ (số lẻ) nên khi quay $180^\\circ$ quanh tâm sẽ không chồng khít lên vị trí ban đầu, do đó Biển $(3)$ không có tâm đối xứng.')
    ]
    l2 = [
        ('\\True Biển $(2)$ không có tâm đối xứng nhưng có $1$ trục đối xứng thẳng đứng',
         'Đúng. Đường thẳng đứng đi qua đỉnh trên của tam giác đều và chính giữa dấu chấm than chia Biển $(2)$ thành hai phần đối xứng nhau, nhưng biển không có tâm đối xứng.'),
        ('Biển $(2)$ có $3$ trục đối xứng vì viền ngoài là tam giác đều',
         'Sai. Dấu chấm than ở giữa chỉ đối xứng qua trục thẳng đứng chứ không đối xứng qua hai đường cao còn lại của tam giác đều, nên Biển $(2)$ chỉ có $1$ trục đối xứng.')
    ]
    l3 = [
        ('\\True Biển $(3)$ không có trục đối xứng và cũng không có tâm đối xứng',
         'Đúng. Ba mũi tên cong của Biển $(3)$ quay cùng một chiều nên không có trục đối xứng nào, và số cánh mũi tên lẻ ($3$) nên cũng không có tâm đối xứng.'),
        ('Biển $(3)$ có $3$ trục đối xứng đi qua tâm hình tròn',
         'Sai. Vì các đầu mũi tên cong hướng cùng một chiều vòng tròn nên qua bất kì đường kính nào, hình ảnh phản chiếu đều đảo ngược chiều mũi tên, tức không có trục đối xứng.')
    ]
    l4 = [
        ('\\True Tâm đối xứng của Biển $(1)$ cách mép ngoài của biển một khoảng bằng $%s\\text{ cm}$, còn chu vi viền ngoài Biển $(2)$ bằng $%s\\text{ cm}$' % (r_tron, 3 * a_tamgiac),
         'Đúng. Tâm đối xứng của Biển $(1)$ trùng với tâm hình tròn nên cách mép ngoài bằng bán kính $\\dfrac{%s}{2} = %s\\text{ cm}$; chu vi tam giác đều viền Biển $(2)$ là $3 \\cdot %s = %s\\text{ cm}$.' % (d_tron, r_tron, a_tamgiac, 3 * a_tamgiac)),
        ('Tâm đối xứng của Biển $(1)$ cách mép ngoài của biển một khoảng bằng $%s\\text{ cm}$, còn chu vi viền ngoài Biển $(2)$ bằng $%s\\text{ cm}$' % (d_tron, 3 * a_tamgiac),
         'Sai. Khoảng cách từ tâm hình tròn đến mép ngoài bằng bán kính $\\dfrac{%s}{2} = %s\\text{ cm}$, không phải đường kính $%s\\text{ cm}$.' % (d_tron, r_tron, d_tron))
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
