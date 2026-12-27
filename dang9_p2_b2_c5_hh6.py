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

def bt_dang9_p2_b2_c5_hh6(self):
    # Dạng 9: Phân tích hai hình vuông bằng nhau chạm nhau tại đỉnh chung O đối xứng tâm (TikZ)
    a = random.choice([3, 4, 5, 6, 7])
    dt_2 = 2 * a * a
    cv_2 = 8 * a

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\fill[black!12] (-1.5,0) rectangle (0,1.5);\n'
        '\\fill[black!12] (0,-1.5) rectangle (1.5,0);\n'
        '\\draw[line width=1pt] (-1.5,0) rectangle (0,1.5);\n'
        '\\draw[line width=1pt] (0,-1.5) rectangle (1.5,0);\n'
        '\\fill (0,0) circle (1.6pt) node[above right] {$O$};\n'
        '\\fill (-1.5,1.5) circle (1pt) node[above left] {$A$};\n'
        '\\fill (1.5,-1.5) circle (1pt) node[below right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Ghép hai hình vuông bằng nhau cạnh $%s\\text{ cm}$ chung nhau đúng một đỉnh $O$ sao cho hai đường chéo đi qua $O$ thẳng hàng trên đoạn $AC$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (a, tikz)
    )

    l1 = [
        ('\\True Điểm $O$ là tâm đối xứng của toàn bộ hình ghép gồm hai hình vuông trên',
         'Đúng. Khi quay hình ghép một nửa vòng quanh điểm $O$, hình vuông phía trên-trái chồng khít lên hình vuông phía dưới-phải và ngược lại. Vậy $O$ là tâm đối xứng.'),
        ('Hình ghép trên không có tâm đối xứng vì hai hình vuông nằm lệch nhau',
         'Sai. Hai hình vuông bằng nhau nằm đối xứng qua đỉnh chung $O$, nên khi quay $180^\\circ$ quanh $O$ hình thu được chồng khít với chính nó.')
    ]
    l2 = [
        ('\\True Hình ghép trên có đúng $2$ trục đối xứng: đường thẳng chứa $AC$ và đường thẳng đi qua $O$ vuông góc với $AC$',
         'Đúng. Đường thẳng $AC$ đi qua hai đường chéo của hai hình vuông và đường thẳng qua $O$ vuông góc $AC$ đều chia hình ghép thành hai nửa chồng khít lên nhau khi gấp.'),
        ('Hình ghép trên có $4$ trục đối xứng giống như một hình vuông',
         'Sai. Hai đường nối trung điểm hai cạnh ngang hoặc dọc của mỗi hình vuông không phải là trục đối xứng của cả hình ghép. Hình ghép chỉ có $2$ trục đối xứng.')
    ]
    l3 = [
        ('\\True Tổng diện tích của hình ghép bằng $%s\\text{ cm}^2$' % (dt_2),
         'Đúng. Diện tích mỗi hình vuông là $%s \\cdot %s = %s\\text{ cm}^2$, nên tổng diện tích hai hình vuông là $2 \\cdot %s = %s\\text{ cm}^2$.' % (a, a, a * a, a * a, dt_2)),
        ('Tổng diện tích của hình ghép bằng $%s\\text{ cm}^2$' % (a * a),
         'Sai. Hình ghép gồm $2$ hình vuông bằng nhau nên tổng diện tích bằng $2 \\cdot %s^2 = %s\\text{ cm}^2$.' % (a, dt_2))
    ]
    l4 = [
        ('\\True Tổng độ dài viền ngoài của hình ghép bằng $%s\\text{ cm}$' % (cv_2),
         'Đúng. Hai hình vuông chỉ chạm nhau tại một điểm $O$ (không có cạnh chung nào bị che khuất) nên chu vi viền ngoài bằng tổng chu vi hai hình vuông: $4 \\cdot %s + 4 \\cdot %s = %s\\text{ cm}$.' % (a, a, cv_2)),
        ('Tổng độ dài viền ngoài của hình ghép bằng $%s\\text{ cm}$' % (6 * a),
         'Sai. Vì hai hình vuông chỉ chung nhau một đỉnh $O$ nên toàn bộ $8$ cạnh đều nằm ở viền ngoài, tổng độ dài là $8 \\cdot %s = %s\\text{ cm}$.' % (a, cv_2))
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
