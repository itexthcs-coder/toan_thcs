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

def bt_dang18_p2_b2_c5_hh6(self):
    # Dạng 18: Bài toán thực tế thiết kế mặt bàn chữ nhật với họa tiết hình bình hành đồng tâm (TikZ)
    L = random.choice([120, 140, 160])
    W = random.choice([60, 80, 100])
    x = random.choice([20, 30, 40])
    while 2 * x >= L:
        x = 20

    mb = L - x
    area_hbh = mb * W
    area_tri2 = x * W

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\coordinate (B) at (5.0,2.4);\n'
        '\\coordinate (C) at (5.0,0);\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (M) at (1.5,2.4);\n'
        '\\coordinate (N) at (3.5,0);\n'
        '\\coordinate (O) at (2.5,1.2);\n'
        '\\fill[black!18] (M)--(B)--(N)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (M)--(D) (N)--(B);\n'
        '\\draw[line width=0.8pt, dashed] (M)--(N) (B)--(D);\n'
        '\\fill (O) circle (1.3pt) node[above right] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$};\n'
        '\\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một người thợ mộc thiết kế mặt bàn gỗ hình chữ nhật $ABCD$ có chiều dài $AB = %s\\text{ cm}$, chiều rộng $BC = %s\\text{ cm}$. Trên hai cạnh đối $AB$ và $CD$, bác chọn hai điểm $M$ và $N$ sao cho $AM = CN = %s\\text{ cm}$, rồi khảm gỗ tối màu phần tứ giác $MBND$ có giao điểm hai đường chéo là $O$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (L, W, x, tikz)
    )

    l1 = [
        ('\\True Phần khảm gỗ $MBND$ là hình bình hành và nhận giao điểm $O$ làm tâm đối xứng của cả mặt bàn lẫn họa tiết',
         'Đúng. Do $MB // DN$ và $MB = DN = %s - %s = %s\\text{ cm}$, tứ giác $MBND$ là hình bình hành; đường chéo $BD$ đi qua tâm đối xứng $O$ của hình chữ nhật $ABCD$ nên $O$ cũng là tâm đối xứng của hình bình hành $MBND$ và của toàn bộ mặt bàn.' % (L, x, mb)),
        ('Phần khảm gỗ $MBND$ là hình thoi vì các đoạn $MD$ và $MB$ bằng nhau',
         'Sai. $MBND$ là hình bình hành (không nhất thiết là hình thoi), nhận $O$ làm tâm đối xứng.')
    ]
    l2 = [
        ('\\True Sau khi khảm họa tiết $MBND$, hoa văn trên mặt bàn không còn trục đối xứng nào',
         'Đúng. Phản xạ qua đường thẳng đứng hoặc đường thẳng nằm ngang đi qua $O$ sẽ đổi chỗ đường chéo $MD$ và $BN$ sang vị trí không trùng với họa tiết ban đầu, nên họa tiết mặt bàn mất hết trục đối xứng dù vẫn giữ được tâm đối xứng $O$.'),
        ('Hoa văn trên mặt bàn vẫn giữ nguyên $2$ trục đối xứng như hình chữ nhật $ABCD$',
         'Sai. Hình bình hành lệch $MBND$ làm mất cả hai trục đối xứng của hình chữ nhật ban đầu, chỉ còn lại tâm đối xứng $O$.')
    ]
    l3 = [
        ('\\True Độ dài đoạn $OM$ bằng độ dài đoạn $ON$ vì $M$ và $N$ đối xứng nhau qua tâm $O$',
         'Đúng. Khi quay mặt bàn một nửa vòng quanh tâm $O$, $A$ biến thành $C$, $B$ biến thành $D$ và vì $AM = CN = %s\\text{ cm}$ nên $M$ biến thành $N$, suy ra $O$ là trung điểm của $MN$ hay $OM = ON$.' % (x)),
        ('Độ dài đoạn $OM$ lớn hơn độ dài đoạn $ON$ vì $M$ nằm gần $A$ hơn',
         'Sai. Vì $AM = CN$ và $O$ là tâm đối xứng của hình chữ nhật $ABCD$ nên $O$ là trung điểm của $MN$, tức $OM = ON$.')
    ]
    l4 = [
        ('\\True Diện tích phần gỗ khảm tối màu $MBND$ bằng $%s\\text{ cm}^2$, phần gỗ sáng màu hai bên có tổng diện tích $%s\\text{ cm}^2$' % (area_hbh, area_tri2),
         'Đúng. Hình bình hành $MBND$ có đáy $MB = %s - %s = %s\\text{ cm}$ và chiều cao bằng $BC = %s\\text{ cm}$, nên diện tích là $%s \\cdot %s = %s\\text{ cm}^2$. Hai tam giác vuông $\\triangle AMD$ và $\\triangle CNB$ ghép lại thành hình chữ nhật kích thước $%s \\times %s$, tổng diện tích bằng $%s\\text{ cm}^2$.' % (L, x, mb, W, mb, W, area_hbh, x, W, area_tri2)),
        ('Diện tích phần gỗ khảm tối màu $MBND$ bằng $%s\\text{ cm}^2$, phần gỗ sáng màu hai bên có tổng diện tích $%s\\text{ cm}^2$' % (area_hbh, area_tri2 // 2),
         'Sai. Mỗi tam giác vuông sáng màu có diện tích $\\dfrac{%s \\cdot %s}{2} = %s\\text{ cm}^2$, nhưng có $2$ tam giác bằng nhau nên tổng diện tích phần sáng màu là $%s\\text{ cm}^2$.' % (x, W, area_tri2 // 2, area_tri2))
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
