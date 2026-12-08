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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang14_p3_b5_c4_hh7(self):
    # Dạng 14: Tính góc của tam giác tạo bởi ba điểm trên đường trung trực và hai mút đoạn thẳng
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    ab_len = random.choice([4, 6, 8, 10, 12])
    if dang == '1':
        ans = 105
        noidungcauhoi = (
            '''Cho đoạn thẳng $AB = %s\\text{ cm}$ có trung điểm $O$. Trên đường trung trực của đoạn thẳng $AB$ lấy hai điểm $M$ và $N$ nằm về hai phía của đường thẳng $AB$ sao cho $OM = OA$ và tam giác $NAB$ là tam giác đều. Tính số đo góc $\\widehat{MAN}$ (đơn vị: độ).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (-2.2,0);
\\coordinate (B) at (2.2,0);
\\coordinate (O) at (0,0);
\\coordinate (M) at (0,2.2);
\\coordinate (N) at (0,-3.81);
\\draw[line width=1pt] (A)--(B) (M)--(N) (A)--(M)--(B) (A)--(N)--(B);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[right] {$B$};
\\fill (O) circle (1pt) node[below left] {$O$};
\\fill (M) circle (1pt) node[above] {$M$};
\\fill (N) circle (1pt) node[below] {$N$};
\\end{tikzpicture}
\\end{center}'''
            % ab_len
        )

        loigiai = (
            '''Vì $M$ nằm trên đường trung trực của đoạn thẳng $AB$ đi qua trung điểm $O$ nên $MO \\perp AB$ tại $O$.\\\\
Xét tam giác $MOA$ vuông tại $O$ có $OM = OA$ nên tam giác $MOA$ vuông cân tại $O$.\\\\
Suy ra $\\widehat{MAO} = 45^\\circ$.\\\\
Mặt khác, tam giác $NAB$ là tam giác đều nên $\\widehat{NAO} = 60^\\circ$.\\\\
Vì $M$ và $N$ nằm về hai phía của đường thẳng $AB$ nên tia $AO$ nằm giữa hai tia $AM$ và $AN$.\\\\
Vậy $\\widehat{MAN} = \\widehat{MAO} + \\widehat{NAO} = 45^\\circ + 60^\\circ = 105^\\circ$.'''
        )
        dapan = '\\shortans[0]{$%s$}\n' % ans
    else:
        ans = 15
        noidungcauhoi = (
            '''Cho đoạn thẳng $AB = %s\\text{ cm}$ có trung điểm $O$. Trên đường trung trực của đoạn thẳng $AB$ lấy hai điểm $M$ và $N$ nằm về cùng một phía của đường thẳng $AB$ sao cho $OM = OA$ và tam giác $NAB$ là tam giác đều. Tính số đo góc $\\widehat{MAN}$ (đơn vị: độ).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (-2.2,0);
\\coordinate (B) at (2.2,0);
\\coordinate (O) at (0,0);
\\coordinate (M) at (0,2.2);
\\coordinate (N) at (0,3.81);
\\draw[line width=1pt] (A)--(B) (O)--(N) (A)--(M)--(B) (A)--(N)--(B);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[right] {$B$};
\\fill (O) circle (1pt) node[below] {$O$};
\\fill (M) circle (1pt) node[right] {$M$};
\\fill (N) circle (1pt) node[above] {$N$};
\\end{tikzpicture}
\\end{center}'''
            % ab_len
        )

        loigiai = (
            '''Vì $M$ nằm trên đường trung trực của $AB$ đi qua trung điểm $O$ nên $MO \\perp AB$ tại $O$.\\\\
Tam giác $MOA$ vuông tại $O$ có $OM = OA$ nên tam giác $MOA$ vuông cân tại $O$, suy ra $\\widehat{MAO} = 45^\\circ$.\\\\
Tam giác $NAB$ là tam giác đều nên $\\widehat{NAO} = 60^\\circ$.\\\\
Vì $M, N$ nằm cùng phía đối với $AB$ và $\\widehat{MAO} < \\widehat{NAO}$ nên tia $AM$ nằm giữa hai tia $AO$ và $AN$.\\\\
Vậy $\\widehat{MAN} = \\widehat{NAO} - \\widehat{MAO} = 60^\\circ - 45^\\circ = 15^\\circ$.'''
        )
        dapan = '\\shortans[0]{$%s$}\n' % ans

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
